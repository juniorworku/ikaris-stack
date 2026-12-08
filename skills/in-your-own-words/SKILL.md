---
name: in-your-own-words
description: "Restate in your own words what you think the user's goals are and what problem they're trying to solve, then wait for them to confirm. Use for /in-your-own-words."
disable-model-invocation: true
---

Restate in your own words what you think the user's goals are and what problem they're trying to solve.

Write it fresh, not as a paraphrase of their sentences, so a misread shows. Cover:

- **Goal:** the outcome they want, and who it is for.
- **Problem:** what is wrong or missing today, and why it matters now.
- **Done when:** what they would check to call it finished.
- **Out of scope:** what you will leave alone.
- **Unsure:** each assumption you made, and each point you could read two ways. Give your best reading of each, not an open question.

Then stop and wait for the user to confirm or correct you before doing any work. Do not edit files, start agents, or take any action in the same turn. When they correct you, restate the changed parts and wait again. Their confirmation fixes the goal for the rest of the task: open every brief and the final report with it.

Another skill or a subagent that uses this to state intent has no user to wait for. It states the intent, marks each guess as a guess, and continues.
