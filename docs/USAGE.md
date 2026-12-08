# Using the ikaris stack

This guide maps each kind of task to the command that handles it. Every command runs in Claude Code. Type it, then your request in plain words.

## The one command to remember

```text
/ikaris:mode <the goal> <the evidence you have> <what done looks like>
```

Ikaris mode reads the request, picks a playbook, opens a checklist, delegates on economical models, and proves the result before it reports. Most of the other skills run from inside it when a step needs them. Use the commands below directly only when you want one specific thing.

A good request names three things:

| Part | Example |
| --- | --- |
| Goal | "Morning briefings stop retrying after a provider outage." |
| Evidence | "Log from 07:02 in `data/logs/engine.log`, provider returned 503 three times." |
| Done | "A test reproduces the outage. The retry keeps going until the provider recovers. `check.sh` is green." |

## Every case

### Understand something

| Situation | Command | You get |
| --- | --- | --- |
| How does this subsystem work? | `/ikaris:how <subsystem or question>` | A walkthrough with file references. Read-only. |
| Why was it built this way? | `/ikaris:why <code, flag or behavior>` | The history from commits and PRs, with what the record doesn't answer. |
| I want to really understand a change | `/ikaris:teach <change or subsystem>` | One explanation built up step by step, with diagrams. |
| Investigate a symptom without changing code | `/ikaris:mode investigate why <symptom>. don't change code.` | A cited diagnosis and hypotheses (Investigation playbook). |
| I'm back after a break on a topic | `/ikaris:recall <topic>` | A current-state brief from your chat history and the repo. |
| What happened in this chat while I was away? | `/ikaris:ketchup` | What changed, plus every decision waiting on you. |
| That last answer was too dense | `/ikaris:bro` | The same answer in plain words. |

### Shape the request before you send it

| Situation | Command | You get |
| --- | --- | --- |
| Check the agent understood my goal | `/ikaris:in-your-own-words <ask>` | Your goal, problem, done check and guesses played back. It waits for your yes or correction before any work. `/ikaris:mode` does this by itself for big or ambiguous asks. |
| Make my prompt better | `/ikaris:sharpen <prompt>` | A deeper rewrite of the prompt. Does not do the task. |
| I can't name what I'm building | `/ikaris:reframe <description>` | The expert terms and prior art, then a rewritten description. |

### Build or fix

| Situation | Command | Playbook |
| --- | --- | --- |
| A bug | `/ikaris:mode <symptom>. repro first, then fix and verify.` | Bug fix: repro, root cause, smallest fix, failing test before fix. |
| A bug with a cheap test path | `/ikaris:tdd <bug>` | Failing test first, then the fix. |
| A new feature or behavior change | `/ikaris:mode add <behavior>. <what must not change>.` | Feature: data shape first, design, delegate, verify. |
| Restructure code, no behavior change | `/ikaris:mode refactor <code> into <shape>. zero behavior change.` | Refactoring: pin current behavior, subtract, reshape, prove equal. |
| Something is slow | `/ikaris:mode <operation> takes <time> on <case>. trace it and fix the measured cause.` | Perf issue: baseline, trace, fix, before and after numbers. |
| Push one metric over many iterations | `/ikaris:mode hillclimb <metric> to <target>.` | Hillclimb: one change, one measurement, keep or revert. |
| Compare design options cheaply | `/ikaris:mode prototype 2-3 options for <thing>.` | Prototype: throwaway variants behind a switcher, then a recommendation. |
| A live leak, spin or glitch | `/ikaris:mode diagnose <symptom> in the running app.` | Runtime forensics: capture, reduce, prove the mechanism. |
| I have a profile or trace file | `/ikaris:mode read <artifact path> and find the cause.` | Trace forensics. |
| A UI must match a reference exactly | `/ikaris:mode make <component> match <reference image>.` | Visual parity: image diff to zero. |
| Large, cross-cutting, or nothing fits | `/ikaris:figure-it-out <task>` | A custom, auditable playbook for the task. |
| Plan work that spans several PRs | `/ikaris:mode plan <change> as small verifiable PRs.` | Multi-phase plan: a checklist file. No code until you say go. |

### Design and review

| Situation | Command | You get |
| --- | --- | --- |
| Settle an API or module shape before coding | `/ikaris:architect <what you're about to build>` | Caller usage, types and module shape. |
| Get several independent attempts and keep the best | `/ikaris:arena <task>` | 2 attempts on different models, judged against a rubric, then merged. |
| Split work across parallel workers | `/ikaris:swarm <task>. one worker per <slice>.` | One aggregated report. Up to 6 workers at once. |
| Try to break my diff | `/ikaris:interrogate <branch or diff>` | Findings from 2 reviewers, kept only when a run proves them. |
| What else could this small change break? | `/ikaris:blast-radius <change>` | The risk surface, with the safety claim proven by running code. |
| Strip noise comments before review | `/ikaris:no-comments` | Comments cut, and the code flagged that needed them. |
| Clean up writing | `/ikaris:unslop <text or files>` | AI tells removed. |
| Write docs, a PR body, a commit message | `/ikaris:technical-writing <what to write>` | Text to the layered doc standard. |
| I measured a number | `/ikaris:benchmark-checklist <the number and how>` | The number vetted before you act on it. |

Built-in Claude Code commands that sit alongside these: `/code-review` for a correctness review of the current diff, `/simplify` for cleanups, `/security-review` for pending changes.

### Ship

| Situation | Command | Notes |
| --- | --- | --- |
| Open a PR | `/ikaris:mode open the pr.` | Small ordered commits and a briefing-style body. Asks before pushing. |
| Check a PR | `/ikaris:mode check on pr <number>.` | One status pass: conflicts, threads, CI. |
| Get a PR green | `/ikaris:mode babysit pr <number>.` | Fixes its own failures and drafts thread replies. Never merges. |
| Watch a PR for days | `/steward` (built-in) | Claude Code's own watcher. |
| Land a verified stack | `/ikaris:mode land the stack.` | Each PR verified by an agent that didn't write it. Merges only after you approve the list. |

The PR playbooks need the GitHub CLI: `brew install gh`, then `gh auth login`.

### Long or unattended work

| Situation | Command | Notes |
| --- | --- | --- |
| Run until done while I'm away | `/ikaris:mode i'm stepping away. <goal>. done means <checks>. keep a decision log.` | Autonomous run. Local work keeps going. Anything needing approval is queued for you. |
| Keep a reviewable trail | `/ikaris:show-me-your-work <task>` | A decision log you can read later. |
| Stop cleanly so it can resume later | `/ikaris:mode pause safely.` | A `wip:` commit and a resume note. |
| Pick up a previous session | `/ikaris:mode pick up where the last session stopped on <branch>.` | Session pickup. Reads the trail and doesn't redo work. |

### Improve the stack and the project

| Situation | Command | You get |
| --- | --- | --- |
| The project has no scripted way to prove behavior | `/ikaris:create-verification-skill` | A project-local `verify-<app>` skill with a feature map. |
| That verify skill drifted from the app | `/ikaris:maintain-verification-skill` | One pass of proven corrections. |
| A long task landed, capture the lesson | `/ikaris:reflect` | Proposed skill edits, applied on your approval. |
| Agents keep making the same mistake | `/ikaris:correct` | Each mistake class fixed at the highest level that works: types, lint, tests, then docs. |
| Agent-facing docs are bloated | `/ikaris:no-prose <dir>` | Enforceable rules moved into code, dead prose cut. |
| Write or edit a skill | `/ikaris:mode write a skill that <does X>.` | Authoring a skill playbook. |
| Test whether a skill change helps | `/ikaris:mode eval <skill change>.` | A blinded experiment against a control. |
| Your own working style as a mode | `/ikaris:automate-me` | A `<you>-mode` skill drafted from your history. |
| Spend less, or more | `/ikaris:setup-models` | A per-person model budget. |
| Not sure which command fits | `/ikaris:help <question>` | The right command and a prompt to paste. |

## What always needs your go-ahead

Ikaris mode does local, reversible work without asking. It always stops and asks before:

- deploys or any production change
- paid API or provider calls, credit purchases, paid extras
- pushing to a remote, creating a remote repo, merging, or force-pushing
- messages to people outside the session: chat, email, tickets, PR comments
- deleting data

The project's own `CLAUDE.md` can add to this list. It cannot shorten it.

## Cost

- Defaults: `sonnet` for code delegates, `opus high` for judgment and review, `haiku` for read-only search. `fable` runs only when you name it.
- Panels are 2 models, not 3. Swarm runs up to 6 workers at once.
- The plugin adds about 3k tokens to each session. Every skill loads only when invoked.
- To spend less: `/ikaris:setup-models` and pick `lean`. For a small task, run the session on Sonnet.
- Full table: `skills/mode/models.md`.

## When a run goes wrong

| Symptom | What to do |
| --- | --- |
| It didn't pick the playbook you wanted | Name it: `/ikaris:mode use the bug fix playbook. <task>`. |
| It claimed done without proof | Say "prove it on the real app". The Prove It Works principle requires evidence, and the reply should paste it. |
| Two fixes failed the same way | Say "attack the premise". It writes the shared assumption down and tests it. |
| It asked about something it could have tried | Say "prototype it instead of asking". |
| It spent too much | Lower the budget with `/ikaris:setup-models`, or cap fan-out in the prompt ("one agent only"). |
| It touched files outside the task | Say so, and give the allowed paths in the next prompt. |
| The same correction keeps coming back | `/ikaris:correct`, so the fix lands in a lint, type or test. |
