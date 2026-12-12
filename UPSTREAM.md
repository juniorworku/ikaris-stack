# Upstream

Adapted from pstack 0.15.51, `cursor/plugins@a19705b` (2026-12-04), MIT. The first commit in this repo is the unmodified import, so `git diff <first commit> -- <path>` shows every change to a file.

Last checked against `cursor/plugins@faa9c56` (2026-12-08): still 0.15.51, and no skill, agent or principle file changed since the import.

## Renamed

| pstack | ikaris |
| --- | --- |
| `poteto-mode` | `mode` (`/ikaris:mode`, "Ikaris mode") |
| `poteto-help` | `help` |
| `setup-pstack` | `setup-models` |
| `poteto-agent` | `worker` (`ikaris:worker`) |
| `skills/principle-*/SKILL.md` | `principles/principle-*.md` |
| `references/bugbot-triage.md` | `references/review-bot-triage.md` |
| `~/.cursor/rules/pstack-models.mdc` | `~/.claude/rules/ikaris-models.md` |

## Changed

- Claude Code native: `Agent`, `Explore`, `isolation: "worktree"`, `AskUserQuestion`, `SendMessage`, `~/.claude/projects` transcripts, the built-in `simplify`, `run`, `loop` and `steward` skills. No Cursor adapter is needed.
- Guardrails: paid calls, deploys, pushes, merges, outward messages and data deletion always ask first, and the project's `CLAUDE.md` wins. Upstream let external actions proceed.
- Models: one file (`skills/mode/models.md`). Defaults moved from Opus xhigh everywhere to Sonnet for code, Opus high for judgment, and Haiku for search. Panels shrank from 3 models to 2, with no Gemini seat. Fan-out is capped.
- Principles moved out of `skills/`, which cuts the always-on context from about 4.9k to about 3.1k tokens and keeps 24 entries out of the `/` menu.
- PR playbooks use `gh` only. Opening a PR asks before pushing, babysit drafts replies and never merges, and shipping merges only an approved list.
- Intent is confirmed, not only restated. `in-your-own-words` covers goal, problem, done check, scope and guesses, then waits for the user's yes. `mode` runs it before big or ambiguous asks instead of restating and proceeding, and `principle-never-block-on-the-human` says confirming intent once is not blocking. Upstream restates and proceeds, and its `in-your-own-words` does not wait.
- One skills tree builds for Claude Code and Codex. Claude tool names resolve on Codex through `skills/mode/references/codex-tools.md`, `agents/openai.yaml` keeps each skill user-only there, and a `SessionStart` hook routes non-trivial tasks to Ikaris mode in both. Playbook choice runs from a signal table, checked by `tests/routing.json`.
- Added `python-best-practices` and `kotlin-best-practices`, `scripts/validate.py`, `docs/USAGE.md`, `docs/NEW-PROJECT.md`, and the `CLAUDE.md` template.

## Removed

`statechart`, `create-formal-verification-skill`, `maintain-formal-verification-skill` (TLA+ and Lean tooling, 650 KB); `make-bot-ui` (Grok Bot webhooks); `ketchup-video`; the `benny` automation (Cursor Automations only); `watch-pr` and the worktree audit scripts (Bun); the `autopilot-full`, `autopilot-stack` and `worktree-cleanup` playbooks; the Cursor guide in `docs/guide`.

## Pulling upstream changes

`tools/forks.json` is the source of truth: the upstream pin, the rename map, and every named fork with its kind, reason and files. `scripts/validate.py` fails when a file differs from the import and no fork declares it.

```bash
python3 scripts/sync_upstream.py          # what changed upstream since the pin, sorted into copy, merge and skipped
python3 scripts/sync_upstream.py --apply  # copy the fork-free changes; repin when nothing needs a hand merge
```

Merge each listed file by hand, keeping the forks it names. Then run `python3 scripts/validate.py`, which also flags upstream-only names a copy brought in.
