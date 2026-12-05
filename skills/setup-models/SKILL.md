---
name: setup-models
description: Pick the budget and per-role models the ikaris stack uses for subagents, and write them to ~/.claude/rules/ikaris-models.md. Use for /ikaris:setup-models, "change ikaris models", "make it cheaper", or "use opus for code".
disable-model-invocation: true
---

# Setup models

Writes `~/.claude/rules/ikaris-models.md`, the override file that `../mode/models.md` reads. Claude Code loads every `.md` in `~/.claude/rules/` into new sessions. Roles you leave out keep their default.

1. **Read the current state.** Read `../mode/models.md` for the roles, defaults and budgets. If `~/.claude/rules/ikaris-models.md` exists, read it and name its budget and any role it pins.
2. **Detect what is available.** The usable values are the `model` and `effort` enums of the `Agent` tool schema in this session. Mark any role value outside them as needing a choice.
3. **Ask for a budget** with `AskUserQuestion` (plain text in `-p` mode): `standard (Recommended)`, `lean`, `deep`. One line each from the Budgets table. Name the current budget if there is one.
4. **Apply it.** Build the role table from that budget. On a re-run, keep any role the user pinned to a value the old budget would not have set.
5. **Show the table and confirm.** Show every role with its value. Ask whether to accept or change a role. Apply changes the user names, then show the final table once.
6. **Write the file.** Overwrite it whole, with no frontmatter:

```text
# ikaris-models: overrides for ../mode/models.md. Rerun /ikaris:setup-models to change.
# Values: <model> <effort>, or inherit (run on the session model).
# budget: <budget>
feature, refactoring: <value>
bug-fix: <value>
perf-issue: <value>
hillclimb: <value>
judgment and prose: <value>
swarm workers: <value>
explore: <value>
arena runners: <value>, <value>
arena cross-judge pool: <value>
interrogate reviewers: <value>, <value>
```

7. **Report** the file path, the budget, and the roles that differ from the default. Say that it takes effect in new sessions, and that this session should read the file before the next spawn.

Never put role lines in a project's `CLAUDE.md`. They are a per-person choice.
