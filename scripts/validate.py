"""Structural checks for the ikaris stack. Run: python3 scripts/validate.py"""

from __future__ import annotations

import pathlib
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

    listed = re.search(r"## Playbooks\n\n.*?\n\n(.+?)\n", (SKILLS / "mode" / "SKILL.md").read_text(), re.S)
    names = {re.sub(r"[^a-z0-9]+", "-", t.strip().rstrip(".").lower()) for t in listed.group(1).split(",")} if listed else set()
    files = {p.stem for p in PLAYBOOKS.glob("*.md")}
    for missing in sorted(names - files):
        errors.append(f"mode lists playbook {missing!r} with no file")
    for orphan in sorted(files - names):
        errors.append(f"playbook file {orphan!r} is not listed in mode/SKILL.md")

    for e in errors:
        print(e)
    print(f"{len(errors)} problem(s), {len(skill_names)} skills, {len(files)} playbooks")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
