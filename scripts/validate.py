"""Structural checks for the ikaris stack. Run: python3 scripts/validate.py"""

from __future__ import annotations

import fnmatch
import json
import os
import pathlib
import subprocess
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
PLAYBOOKS = SKILLS / "mode" / "playbooks"

# Names that only exist in the upstream Cursor plugin. A hit means a port was missed.
UPSTREAM_ONLY = re.compile(
    r"poteto|\bpstack\b|\.cursor/|cursor-team-kit|generalPurpose|readonly: true|"
    r"\bAskQuestion\b|\.mdc\b|/deslop|control-ui|control-cli|claude-opus-5|gemini-|"
    r"environment: \"cloud\"|cloud_base_branch|origin pr\b|Cursor's"
)
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
SKILL_REF = re.compile(r"\*\*([a-z][a-z0-9-]+)\*\* skill")
BUILTIN_SKILLS = {"simplify", "run", "loop", "steward", "code-review"}


def md_files() -> list[pathlib.Path]:
    return sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts)


def main() -> int:
    errors: list[str] = []
    skill_names = {p.parent.name for p in SKILLS.glob("*/SKILL.md")}

    for path in sorted(SKILLS.glob("*/SKILL.md")):
        rel = path.relative_to(ROOT)
        fm = FRONTMATTER.match(path.read_text())
        if not fm:
            errors.append(f"{rel}: missing frontmatter")
            continue
        fields = dict(
            line.split(":", 1) for line in fm.group(1).splitlines() if re.match(r"^[a-z-]+:", line)
        )
        if fields.get("name", "").strip() != path.parent.name:
            errors.append(f"{rel}: name must equal folder name {path.parent.name!r}")
        if not fields.get("description", "").strip():
            errors.append(f"{rel}: empty description")
        if fields.get("disable-model-invocation", "").strip() != "true":
            errors.append(f"{rel}: set disable-model-invocation: true to keep session context small")

    for path in md_files():
        rel = path.relative_to(ROOT)
        text = path.read_text()
        if rel.parts[0] not in {"UPSTREAM.md", "README.md", "docs"}:
            for n, line in enumerate(text.splitlines(), 1):
                if UPSTREAM_ONLY.search(line):
                    errors.append(f"{rel}:{n}: upstream-only name: {line.strip()[:90]}")
        for target in LINK.findall(text):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            if not (path.parent / target).resolve().exists():
                errors.append(f"{rel}: broken link {target}")
        for name in SKILL_REF.findall(text):
            if name not in skill_names | BUILTIN_SKILLS:
                errors.append(f"{rel}: unknown skill **{name}**")

    section = (SKILLS / "mode" / "SKILL.md").read_text().split("## Playbooks", 1)[-1]
    rows = re.findall(r"^\| ([A-Z][^|]+?) \| ([^|]+?) \|$", section, re.M)
    names = {re.sub(r"[^a-z0-9]+", "-", title.lower()) for title, _ in rows if title != "Playbook"}
    files = {p.stem for p in PLAYBOOKS.glob("*.md")}
    for missing in sorted(names - files):
        errors.append(f"mode lists playbook {missing!r} with no file")
    for orphan in sorted(files - names):
        errors.append(f"playbook file {orphan!r} is not listed in mode/SKILL.md")

    errors += check_skill_policies(skill_names) + check_manifests() + check_forks()

    for e in errors:
        print(e)
    print(f"{len(errors)} problem(s), {len(skill_names)} skills, {len(files)} playbooks")
    return 1 if errors else 0


def check_skill_policies(skill_names: set[str]) -> list[str]:
    """Codex ignores disable-model-invocation; agents/openai.yaml keeps each skill user-only there."""
    want = "policy:\n  allow_implicit_invocation: false\n"
    return [
        f"skills/{name}/agents/openai.yaml: must be exactly {want!r}"
        for name in sorted(skill_names)
        if not (path := SKILLS / name / "agents" / "openai.yaml").is_file() or path.read_text() != want
    ]


def check_manifests() -> list[str]:
    """Both builds ship one version, and every hook command and manifest path exists."""
    errors: list[str] = []
    claude = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())
    market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
    codex = json.loads((ROOT / ".codex-plugin" / "plugin.json").read_text())
    versions = {claude["version"], codex["version"], *(p["version"] for p in market["plugins"])}
    if len(versions) != 1:
        errors.append(f"plugin versions differ: {sorted(versions)}")
    for key in ("skills", "hooks"):
        if not (ROOT / codex[key]).exists():
            errors.append(f".codex-plugin/plugin.json: {key} path {codex[key]} is missing")
    for hooks in (ROOT / "hooks").glob("*hooks.json"):
        for group in json.loads(hooks.read_text())["hooks"]["SessionStart"]:
            for hook in group["hooks"]:
                script = hook["command"].replace('"', "").replace("${CLAUDE_PLUGIN_ROOT}", str(ROOT))
                if not os.access(script.split()[0], os.X_OK):
                    errors.append(f"hooks/{hooks.name}: {script.split()[0]} is not an executable file")
    return errors


def check_forks() -> list[str]:
    """Every file that differs from the unmodified upstream import belongs to a named fork."""
    doc = json.loads((ROOT / "tools" / "forks.json").read_text())
    base = doc["upstream"]["import"]
    git = ["git", "-C", str(ROOT)]
    if subprocess.run([*git, "cat-file", "-e", base], capture_output=True).returncode:
        print(f"note: import commit {base} not in this clone; fork coverage not checked")
        return []
    scope = ["skills", "agents", "principles"]
    status = subprocess.run(
        [*git, "diff", "-M", "--name-status", base, "--", *scope], capture_output=True, text=True
    ).stdout
    untracked = subprocess.run(
        [*git, "ls-files", "--others", "--exclude-standard", "--", *scope], capture_output=True, text=True
    ).stdout
    changed = {line.split("\t")[-1] for line in status.splitlines()} | set(untracked.split())
    declared = [f for fork in doc["forks"].values() for f in fork["files"]]
    errors = [
        f"tools/forks.json: {path} differs from upstream but no fork declares it"
        for path in sorted(changed)
        if not any(fnmatch.fnmatch(path, pattern) for pattern in declared)
    ]
    for name, fork in doc["forks"].items():
        for pattern in fork["files"]:
            exists = any(ROOT.glob(pattern))
            if exists == (fork["kind"] == "removed"):
                errors.append(f"tools/forks.json: fork {name!r} lists {pattern}, which {'still exists' if exists else 'is missing'}")
    return errors


if __name__ == "__main__":
    sys.exit(main())
