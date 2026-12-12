# Codex map

The ikaris skills name Claude Code's tools. On Codex, read each name through this file. Check the tool schemas the session exposes before you rely on a row: Codex builds differ.

## Tools

| Named in a skill | On Codex |
| --- | --- |
| `Read`, `Bash`, Grep, Glob | `shell` (`cat`, `sed -n`, `rg`, `find`) |
| `Edit`, `Write` | `apply_patch` |
| `WebSearch`, `WebFetch` | `web_search`, or `shell` with `curl` |
| `Skill` tool, `/ikaris:<name>` | Skills load natively. The user types `$ikaris:<name>`. Inside a run, read `../<name>/SKILL.md` from the mode folder and follow it. |
| Todo tool (`TodoWrite`, `TaskCreate`) | `update_plan` |
| `AskUserQuestion` | Ask in plain text and end the turn. Use `request_user_input` only in Plan mode, where its answer comes back. |
| `Agent` | `spawn_agent`. Several calls in one response run in parallel. |
| `SendMessage` to a running agent | `send_input` where the session has it. Otherwise spawn a fresh agent with the original brief plus the new directive. |
| Wait for an agent | `wait_agent`, then read its final message. |
| `TaskStop` | `close_agent`, or `interrupt_agent` where that is the tool listed. |
| `run_in_background: true` | Nothing to set: `spawn_agent` already runs beside your turn. |
| `Monitor`, `ScheduleWakeup` | No equivalent. Poll inside the turn with a bounded `shell` loop, or tell the user what to rerun and when. |

## Agents

| Named in a skill | On Codex |
| --- | --- |
| `subagent_type: "ikaris:worker"` | `spawn_agent` whose brief's first line is `Read <mode folder>/worker.md before anything else.` |
| `subagent_type: "general-purpose"` | `spawn_agent`, `agent_type: "default"` where the schema has the field. |
| `subagent_type: "Explore"` | `spawn_agent`, `agent_type: "explorer"` where available. The brief says "do not edit files": a role does not enforce read-only. |
| `subagent_type: "ikaris:comment-sicko"` | `spawn_agent` whose brief tells it to read `../../agents/comment-sicko.md` from the mode folder first. |
| `isolation: "worktree"` | No flag. Before spawning a writer, run `git worktree add -b <branch> <path> <base-sha>`, check its `HEAD`, and put the absolute path in the brief as the only place to edit. |

## Models

`models.md` names Claude models. Read them as tiers and use the Codex models this account has:

| Claude tier | Codex |
| --- | --- |
| `haiku` | the smallest fast model |
| `sonnet` | the default coding model |
| `opus` | the strongest model |
| `fable` | none, unless the user names a model for this task |

Pass `model` and `reasoning_effort` on `spawn_agent` only where its schema has them. Where it has neither, say once that the run uses the session's model. A two-seat panel (arena, interrogate) wants two different models; with only one, vary `reasoning_effort` and say the panel was less diverse.

Overrides live in `${CODEX_HOME:-~/.codex}/ikaris-models.md`, in the same `<role>: <model> <effort>` format. Codex does not load it on its own, so read it when a role needs resolving. `setup-models` writes it there on Codex.

## Built-in Claude skills

| Named in a skill | On Codex |
| --- | --- |
| `simplify` | Review your own diff for reuse, needless complexity, wasted work and patch-over-symptom fixes, then apply the fixes. |
| `run` | Start the app with `shell` and observe the real output. |
| `code-review` | Spawn one read-only reviewer with the diff and the task's goal; check each finding before you act on it. |
| `loop`, `steward` | No equivalent. Repeat the check inside the turn while it can finish there; otherwise report the last state and what to rerun. |
| `anthropic-skills:skill-creator` | Write `SKILL.md` by hand with `name` and `description` frontmatter. |

## Paths

| Named in a skill | On Codex |
| --- | --- |
| `CLAUDE.md` | `AGENTS.md` (read both when both exist) |
| `~/.claude/rules/ikaris-models.md` | `${CODEX_HOME:-~/.codex}/ikaris-models.md` |
| `~/.claude/projects/<slug>/` transcripts | `${CODEX_HOME:-~/.codex}/sessions/YYYY/MM/DD/*.jsonl`. Keep only files whose first line's `payload.cwd` is this workspace. Never read other projects' sessions. |
| `~/.claude/skills/`, `.claude/skills/` | `${CODEX_HOME:-~/.codex}/skills/` for a personal skill, `.agents/skills/` for a project one |
| `~/.claude/plugins/` | `${CODEX_HOME:-~/.codex}/plugins/`. Never edit the installed copy. |

## Routing

The plugin's `SessionStart` hook routes non-trivial tasks to Ikaris mode on Codex too, after the user trusts it in `/hooks`. In a skills-only install there is no hook: put the routing block from `templates/AGENTS-workflow.md` in the project's `AGENTS.md`.
