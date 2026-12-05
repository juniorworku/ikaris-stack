# ikaris-stack

Ikaris mode for Claude Code: rigorous engineering workflows that write less code, prove it works, and spend the model allowance carefully.

It is a Claude Code plugin (`ikaris`) and its own marketplace (`ikaris-stack`). It is adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack), MIT licensed. See [UPSTREAM.md](UPSTREAM.md) for what changed.

## Install

```text
/plugin marketplace add juniorworku/ikaris-stack
/plugin install ikaris@ikaris-stack
```

Then follow [docs/NEW-PROJECT.md](docs/NEW-PROJECT.md) for each project.

## Use

```text
/ikaris:mode <goal> <evidence> <what done looks like>
```

[docs/USAGE.md](docs/USAGE.md) lists the command for every case: understanding code, bugs, features, refactors, perf, design review, PRs, overnight runs, and improving the stack itself. Not sure? `/ikaris:help <question>`.

## What's inside

| Path | What |
| --- | --- |
| `skills/mode/` | Ikaris mode: guardrails, principles index, subagent rules, and 19 playbooks |
| `skills/mode/models.md` | The one place model roles, fan-out caps and escalation live |
| `skills/*/` | 32 more skills, each invoked as `/ikaris:<name>` |
| `principles/` | 24 one-rule principles, read on demand (not in the `/` menu) |
| `agents/` | `ikaris:worker` (delegate) and `ikaris:comment-sicko` (comment reviewer) |
| `templates/` | The `CLAUDE.md` block each project fills in |
| `scripts/validate.py` | Structural checks: frontmatter, links, skill references, playbook list, leftover upstream names |

## Change the stack

1. Edit the skill or playbook. Keep the prose short. Put rules in `scripts/validate.py` when a check can enforce them.
2. Run `python3 scripts/validate.py` and `claude plugin validate .`.
3. Bump `version` in `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`.
4. Commit, then update installs with `claude plugin update ikaris@ikaris-stack`.

## License

MIT. Includes work by Lauren Tan (pstack). See [LICENSE](LICENSE).
