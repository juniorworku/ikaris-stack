# Prompts worth copying

Swap in the real paths, skills, and done checks. Informal wording works.

## Understand

- `/ikaris:mode read <thread>. restate the underlying issue in your own words, in plain english.`
- `/ikaris:in-your-own-words <long or messy ask>`
- `/ikaris:sharpen <the prompt you're about to send>`
- `/ikaris:reframe <what you're building, in your own words>`
- `/ikaris:mode investigate why <symptom>. give me what we know, what data you used, and your best hypotheses. don't change any code yet.`
- `use /ikaris:how to understand <subsystem>. then use /ikaris:why to find out why it broke recently.`
- `/ikaris:recall my work on <topic> from last week, then read <issue>.`
- `/ikaris:teach me why you implemented it this way and not <other way>. what did you trade off?`
- `/ikaris:mode take over this branch. read the decision log, find what's done, and continue. don't redo finished work.`

## Build

- Bug: `/ikaris:mode <symptom>. repro first, then fix and verify.`
- Bug in an app: `/ikaris:mode repro this with /verify-<app>. if it repros on main, fix it and show me a video as proof.`
- Bug with a cheap test: `/ikaris:mode repro <bug> first. if there's a cheap test path, /ikaris:tdd it. then fix and rerun.`
- Feature: `/ikaris:mode add <behavior>. <current output> stays byte-identical. verify both.`
- Refactor: `/ikaris:mode move <code> into one module, zero behavior change. record the current output first and prove it's unchanged after.`
- Perf: `/ikaris:mode <operation> takes <time> on <fixture>. trace it, fix the measured cause, show me before and after.`

## Design and plan

- `/ikaris:mode prototype a few options for <feature>. take screenshots or videos for me to compare.`
- `/ikaris:mode we need <feature>. /ikaris:architect it first, and answer open questions with prototypes. let me review before proceeding.`
- `/ikaris:mode write a tutorial for how i would use <new package> first. then /ikaris:teach me why it beats the current one.`
- `ask /ikaris:arena for a second opinion on this thread and our approach.`
- `/ikaris:mode turn this design into a plan. small verifiable PRs, each with its own verification steps.`
- `/ikaris:mode plan the migration of <library> to <target>. small verifiable PRs. the result must match the original exactly, bugs included.`

## Review and ship

- `/ikaris:interrogate the whole branch, but skeptically. don't change anything yet. no nitpicks unless it's a real bug or regression.` Read the Dropped list too.
- `/ikaris:no-prose <dir or repo>` audits agent-facing markdown, encodes enforceable rules in code and lints, and prunes the rest by blinded ablation.
- `/ikaris:swarm check every package under <dir> against its check script. one worker per package. one report.`
- `/ikaris:mode open the pr. small ordered commits, evidence in the description.`
- `/ikaris:mode babysit this pr. get it green.` For status only: `/ikaris:mode check on pr <number>. anything outstanding?`
- `/ikaris:mode land the stack.`

## Away and back

- `/ikaris:mode im going to bed. <goal> in a fresh worktree off <base>. done means <checks>. keep a decision log. don't ask me before committing. /loop until done. if you're truly stuck after a few hours, stop and write up why.`
- `/ikaris:show-me-your-work catch me up on what you did last night.` Read its Attention section first.
- `/ikaris:ketchup` catches you up on this chat since your last message and lists every call that waits on you.
- `/ikaris:reflect capture what we learned so the next run doesn't repeat it.` Approve only edits that change a future decision.
- `/ikaris:bro` restates the last reply in plain words.
