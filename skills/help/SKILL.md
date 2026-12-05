---
name: help
description: Guides users through the ikaris stack, /ikaris:mode, and picking the skill, playbook, or principle for a task. Type /ikaris:help with a question.
disable-model-invocation: true
---

# Ikaris help

Answer the user's question about the ikaris stack, hand them a prompt they can send, and link the file the answer came from. For a help question, don't start the work. The user asked how, and a run spends real allowance, so let them send the prompt.

A message that asks for work, such as "use ikaris to fix this bug", is not a help question. Read [`mode`](../mode/SKILL.md) and do the work under it.

The case-by-case guide is `docs/USAGE.md` at the plugin root (two folders up from this file). Read it before you answer and trust it when it disagrees with this file. Setting up a new project is `docs/NEW-PROJECT.md`. Prompt wording is [`references/prompting.md`](references/prompting.md), and copyable prompts are [`references/recipes.md`](references/recipes.md).

## Find out what they need

Infer the need from the message. If it is still unclear, ask one multiple-choice question with these options, then answer only the one they pick: Get set up, Start a task, Pick a skill, Fix a run that went wrong, Make it my own.

Check the state that changes the answer, and mention it only when it does:

- No `~/.claude/rules/ikaris-models.md` means `/ikaris:setup-models` hasn't run, so every role uses the defaults in `../mode/models.md`.
- No verify skill in the project (a `.claude/skills/verify-*` or a project skill that runs and drives the app) means agents can't prove behavior. Mention `/ikaris:create-verification-skill` when the question is about proving a change works.
- No `CLAUDE.md` workflow block in the project means agents don't know its check commands. Point at `docs/NEW-PROJECT.md`.
- No `gh` on the machine means the PR playbooks stop at a local branch. Mention `brew install gh` and `gh auth login`.

## Answer

- **Get set up** → `docs/NEW-PROJECT.md`.
- **Start a task** → `/ikaris:mode <goal, the evidence, what done looks like>`. It picks the playbook.
- **Pick a skill** → the "Every case" table in `docs/USAGE.md`. Give the one row that fits.
- **Fix a run** → the "When a run goes wrong" section of `docs/USAGE.md`.
- **Make it my own** → `/ikaris:automate-me` for a personal mode, `/ikaris:setup-models` for cost, `/ikaris:reflect` and `/ikaris:correct` to fold lessons back in.

## Reply

Lead with the answer in one or two sentences. Then one prompt the user can paste, in a code block, using `/ikaris:<name>`. Then the file it came from. Apply the **unslop** skill.
