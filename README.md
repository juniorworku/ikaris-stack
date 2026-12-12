# ikaris-stack

Ikaris mode for Claude Code and Codex: tell it your goal, it confirms it with you when the ask is big or ambiguous, then runs the right workflow for the task. It keeps code concise, simple and verified, and spends the model allowance carefully.

It is a plugin (`ikaris`) and its own marketplace (`ikaris-stack`) for both harnesses, built from one `skills/` tree. It is adapted from Lauren Tan's [pstack](https://github.com/cursor/plugins/tree/main/pstack), MIT licensed. It tracks upstream and carries named forks, each declared in [`tools/forks.json`](tools/forks.json). See [UPSTREAM.md](UPSTREAM.md).

## Install

**Claude Code**

```text
/plugin marketplace add juniorworku/ikaris-stack
/plugin install ikaris@ikaris-stack
```

Or from a terminal: `claude plugin marketplace add juniorworku/ikaris-stack`, then `claude plugin install ikaris@ikaris-stack`. Type skills as `/ikaris:<name>`.

**Codex**

```shell
codex plugin marketplace add juniorworku/ikaris-stack
codex plugin add ikaris@ikaris-stack
```

Then trust the routing hook once with `/hooks`. Type skills as `$ikaris:<name>`; `/skills` lists them. Codex runs the same skills, reading Claude tool names through [`skills/mode/references/codex-tools.md`](skills/mode/references/codex-tools.md). Where Codex has no equivalent (`Monitor`, `ScheduleWakeup`, `loop`, `steward`, worktree isolation as a flag), the map says what to do instead.

**Automatic routing.** Both builds add a `SessionStart` hook that points the agent at Ikaris mode for any non-trivial task: more than one file, a design choice, a bug of unknown cause, a perf issue, or a long or ambiguous ask. Set `IKARIS_ROUTING=off` to turn it off. A skills-only install has no hook; paste [`templates/AGENTS-workflow.md`](templates/AGENTS-workflow.md) into the project's `AGENTS.md` instead.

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
| `skills/mode/references/codex-tools.md` | How each Claude tool, agent type, built-in skill and path maps onto Codex |
| `skills/*/agents/openai.yaml` | Keeps every skill user-only on Codex, as `disable-model-invocation` does on Claude Code |
| `hooks/` | The `SessionStart` routing hook for both harnesses |
| `templates/` | The `CLAUDE.md` and `AGENTS.md` blocks each project fills in |
| `tools/forks.json` | Upstream pin, rename map, and every named fork from pstack with its reason |
| `tests/routing.json` | Sample asks and the playbook each should get |
| `scripts/validate.py` | Structural checks: frontmatter, links, routing table, Codex policy files, manifest versions, hook scripts, fork coverage, leftover upstream names |
| `scripts/sync_upstream.py` | Reports upstream changes since the pin; `--apply` copies the fork-free ones |
| `scripts/route_check.py` | Checks the routing samples offline; `--live claude` or `--live codex` asks a model (one short call) |

## Change the stack

1. Edit the skill or playbook. Keep the prose short and in Claude Code's tool names; add a row to `codex-tools.md` for any new tool. Put rules in `scripts/validate.py` when a check can enforce them.
2. If the edit departs from upstream, add the file to a fork in `tools/forks.json`, or declare a new fork with its reason. The validator fails on an undeclared change.
3. Run `python3 scripts/validate.py`, `python3 scripts/route_check.py` and `claude plugin validate .`.
4. Bump `version` in `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` and `.codex-plugin/plugin.json`.
5. Commit, then update installs: `claude plugin update ikaris@ikaris-stack`, and on Codex `codex plugin marketplace upgrade`.

## Take upstream changes

```shell
python3 scripts/sync_upstream.py          # what changed in pstack since the pin
python3 scripts/sync_upstream.py --apply  # copy the fork-free changes; repin when none need a hand merge
```

Merge the files it lists by hand, keeping the named forks, then run the checks above.

## License

MIT. Includes work by Lauren Tan (pstack). See [LICENSE](LICENSE).
