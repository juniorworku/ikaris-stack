"""Check that the mode's routing table sends sample asks to the expected playbook.

    python3 scripts/route_check.py                    # offline: every expected playbook exists
    python3 scripts/route_check.py --live claude      # one headless Claude Code call
    python3 scripts/route_check.py --live codex       # one `codex exec` call

A live run sends the table and all asks in one prompt and scores the answer, so it costs one
short model call on your plan. It tests whether the table is clear enough to route by, not a
whole session.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
CASES = json.loads((ROOT / "tests" / "routing.json").read_text())


def routing_section() -> str:
    text = (ROOT / "skills" / "mode" / "SKILL.md").read_text()
    return "## Playbooks" + text.split("## Playbooks", 1)[1]


def playbooks(section: str) -> set[str]:
    return {t for t, _ in re.findall(r"^\| ([A-Z][^|]+?) \| ([^|]+?) \|$", section, re.M)} - {"Playbook"}


def ask_model(harness: str, prompt: str) -> str:
    if harness == "claude":
        run = subprocess.run(["claude", "-p", "--model", "sonnet", prompt], capture_output=True, text=True, timeout=300)
        return run.stdout
    with tempfile.NamedTemporaryFile("r", suffix=".txt") as out:
        subprocess.run(
            ["codex", "exec", "--skip-git-repo-check", "-s", "read-only", "--output-last-message", out.name, prompt],
            capture_output=True, text=True, timeout=300, cwd=tempfile.gettempdir(),
        )
        return pathlib.Path(out.name).read_text()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--live", choices=["claude", "codex"])
    args = parser.parse_args()
    section = routing_section()
    names = playbooks(section) | {"direct"}
    unknown = [c["expect"] for c in CASES if c["expect"] not in names]
    if unknown:
        print(f"tests/routing.json expects unknown playbooks: {unknown}")
        return 1
    print(f"{len(CASES)} cases, every expected playbook exists.")
    if not args.live:
        return 0
    asks = "\n".join(f"{i}. {c['ask']}" for i, c in enumerate(CASES, 1))
    prompt = (
        "Use no tools. Below is a routing table from a workflow skill, then numbered asks a user "
        "might send. For each ask, pick the playbook the table assigns, or `direct` when the table "
        "says to work directly. Reply with only a JSON array of the names, in order.\n\n"
        f"{section}\n\nAsks:\n{asks}"
    )
    answer = ask_model(args.live, prompt)
    match = re.search(r"\[.*\]", answer, re.S)
    if not match:
        print(f"No JSON array in the {args.live} answer:\n{answer[:500]}")
        return 1
    picked = json.loads(match.group(0))

    def norm(name: object) -> str:
        return re.sub(r"[^a-z0-9]+", "-", str(name).lower()).strip("-")

    misses = [(c, p) for c, p in zip(CASES, picked) if norm(p) != norm(c["expect"])]
    for case, got in misses:
        print(f"  miss: {case['ask']!r}: expected {case['expect']}, got {got}")
    print(f"{args.live}: {len(CASES) - len(misses)}/{len(CASES)} routed as expected.")
    return 1 if misses or len(picked) != len(CASES) else 0


if __name__ == "__main__":
    sys.exit(main())
