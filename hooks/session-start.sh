#!/bin/sh
# SessionStart hook for Claude Code and Codex: prints the routing instruction, which both
# harnesses add to the session. Set IKARIS_ROUTING=off to turn it off.
set -eu
[ "${IKARIS_ROUTING:-on}" != off ] || exit 0
# Codex may not export CLAUDE_PLUGIN_ROOT to the hook, so fall back to this script's folder.
root=${CLAUDE_PLUGIN_ROOT:-$(CDPATH='' cd -- "$(dirname -- "$0")/.." && pwd)}
sed "s|MODE_PATH|$root/skills/mode/SKILL.md|" "$root/hooks/routing.md"
