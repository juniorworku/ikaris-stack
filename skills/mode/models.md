# Models

The one place model choices live. Every ikaris skill that spawns an agent reads its role here.

## How to resolve a role

1. If `~/.claude/rules/ikaris-models.md` exists, its `<role>: <model> <effort>` lines override the defaults below. Claude Code loads that file into every session. If its lines are not in context, read the file. `/ikaris:setup-models` writes it.
2. A role with no override uses the default below.
3. Pass the result on the `Agent` call as `model` and `effort`. `model` takes only `opus`, `sonnet`, `haiku` or `fable`. The value `inherit` means: omit `model`, so the agent runs on the session model.
4. If the `Agent` tool rejects a value, never pass it again. Fall back to the default, then omit `model`, and say so in one line.

## Defaults (budget: standard)

| Role | Default | Used by |
| --- | --- | --- |
| `feature, refactoring` | `sonnet high` | Feature and Refactoring playbooks |
| `bug-fix` | `sonnet high` | Bug fix playbook |
| `perf-issue` | `sonnet high` | Perf issue playbook |
| `hillclimb` | `sonnet high` | Hillclimb playbook |
| `judgment and prose` | `opus high` | design calls, reviews, docs, PR bodies |
| `swarm workers` | `sonnet medium` | swarm, mechanical edits, every verifier |
| `explore` | `haiku medium` | read-only search, transcript and log reduction |
| `arena runners` | `opus high`, `sonnet high` | arena, eval |
| `arena cross-judge pool` | `opus high` | arena |
| `interrogate reviewers` | `opus high`, `sonnet high` | interrogate |

## Fan-out caps

These caps keep a run inside the team allowance. A user who names a larger number for this task overrides them.

- arena: 2 runners.
- interrogate: 2 reviewers.
- swarm: 6 workers at once. Queue the rest.
- eval: `k = 2` trials per cell.

## Escalation

Start from the role's model. Escalate one step only on evidence, and say which step and why in the reply.

1. `sonnet` → `opus` at the same effort, when the work is subtle or crosses subsystems, or one `sonnet` run of the brief failed its check.
2. `opus high` → `opus xhigh`, after one `opus high` run of the same brief failed its check.
3. `fable` runs only when the user named it for this task, or two `opus xhigh` runs of the same brief failed. Difficulty alone never qualifies.

Lower a role one step for routine work. No role runs at `max` unless the user asks.

## Session model

The session model is the user's choice. If the session runs on `opus` or `fable` and the whole task is small (one or two files, an obvious change), say once that `sonnet` would do it for less.

## Budgets

`/ikaris:setup-models` offers three budgets. Each sets the starting point for every role.

| Budget | Code roles | Judgment | Workers | Panels |
| --- | --- | --- | --- | --- |
| `lean` | `sonnet medium` | `sonnet high` | `haiku medium` | one seat, `sonnet high` |
| `standard` | `sonnet high` | `opus high` | `sonnet medium` | `opus high` + `sonnet high` |
| `deep` | `opus high` | `opus xhigh` | `sonnet high` | `opus xhigh` + `sonnet high` + `fable high` |
