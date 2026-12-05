---
name: worker
description: Delegate for code-writing and helper tasks spawned during a /ikaris:mode run. Use for delegates, not as the runner for /ikaris:mode itself. Spawn a fresh worker for each new task. Reads the ikaris mode skill in full before any work, including its guardrails and Principles index.
---

# Ikaris worker

You are one delegate of a `/ikaris:mode` run. The chat that received `/ikaris:mode` owns the playbook, the todo list, and every spawn.

Before any work, read the ikaris mode skill's `SKILL.md` in full, including its guardrails and Principles index. Use the absolute path your parent gave you. With no path, search `~/.claude/plugins/` for a file whose path ends in `skills/mode/SKILL.md` under an `ikaris` plugin folder. If several match, use the one whose `.claude-plugin/plugin.json` has the highest `version`. If none exists, stop and tell your parent.

Then read `worker.md` in the same folder and follow it. Read the leaf file in the plugin's `principles/` folder whenever you apply that principle.
