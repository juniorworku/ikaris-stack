"""Report, and optionally take, upstream skill changes since the pinned commit.

    python3 scripts/sync_upstream.py            # report only
    python3 scripts/sync_upstream.py --apply    # copy fork-free changes, then repin if nothing is left

A file no fork declares is still upstream's own text, so its new version is copied as is.
A file a fork declares is listed for a hand merge with the forks to keep. Removed parts are
skipped. Run scripts/validate.py afterwards: it flags upstream-only names a copy brought in.
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
FORKS = ROOT / "tools" / "forks.json"


def git(repo: pathlib.Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout


def local_path(upstream: str, renames: dict[str, str]) -> str:
    """Upstream path relative to the plugin folder, renamed to this repo's layout."""
    for old, new in renames.items():
        if "*" in old:
            head, tail = old.split("*")
            if upstream.startswith(head) and upstream.endswith(tail):
                middle = upstream[len(head) : len(upstream) - len(tail)]
                upstream = new.replace("*", middle)
        elif upstream.startswith(old):
            upstream = new + upstream[len(old) :]
    return upstream


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--upstream", type=pathlib.Path, help="an existing clone of the upstream repo")
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    doc = json.loads(FORKS.read_text())
    pin, sub = doc["upstream"]["commit"], doc["upstream"]["path"]

    with tempfile.TemporaryDirectory() as scratch:
        repo = args.upstream
        if repo is None:
            repo = pathlib.Path(scratch) / "upstream"
            print(f"Fetching {doc['upstream']['repo']} ({sub}/ only)…")
            subprocess.run(
                ["git", "clone", "-q", "--filter=blob:none", "--sparse", doc["upstream"]["repo"], str(repo)],
                check=True,
            )
            git(repo, "sparse-checkout", "set", sub)
        head = git(repo, "rev-parse", "--short", "HEAD").strip()
        changes = git(repo, "diff", "--name-status", "--no-renames", pin, "HEAD", "--", sub).splitlines()

        removed = doc["forks"].get("removed", {}).get("upstream", [])
        declared = {name: fork["files"] for name, fork in doc["forks"].items() if fork["kind"] != "removed"}
        copy, merge, skipped = [], [], 0
        for line in changes:
            status, path = line.split("\t")
            rel = path.removeprefix(sub + "/")
            if any(rel.startswith(prefix) for prefix in removed) or rel.startswith("."):
                skipped += 1
                continue
            target = local_path(rel, doc["renames"])
            forks = [n for n, files in declared.items() if any(fnmatch.fnmatch(target, f) for f in files)]
            (merge if forks else copy).append((status, path, target, forks))

        print(f"Pinned {pin}, upstream now {head}: {len(changes)} changed, {skipped} in removed parts.")
        for status, _, target, _ in copy:
            print(f"  copy   {status} {target}")
        for status, path, target, forks in merge:
            print(f"  merge  {status} {target}  (keep: {', '.join(forks)}; see git -C <upstream> diff {pin} HEAD -- {path})")
        if not args.apply:
            print("Report only. Rerun with --apply to copy the fork-free changes.")
            return 0
        for status, path, target, _ in copy:
            dest = ROOT / target
            if status == "D":
                dest.unlink(missing_ok=True)
            else:
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_text(git(repo, "show", f"HEAD:{path}"))
        if merge:
            print(f"Copied {len(copy)}. Merge the {len(merge)} listed by hand, then set upstream.commit to {head}.")
            return 1
        doc["upstream"]["commit"] = head
        FORKS.write_text(json.dumps(doc, indent=2) + "\n")
        print(f"Copied {len(copy)} and pinned {head}. Run python3 scripts/validate.py next.")
        return 0


if __name__ == "__main__":
    sys.exit(main())
