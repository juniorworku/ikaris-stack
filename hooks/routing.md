<ikaris-routing>
You have the ikaris stack. Its mode file is MODE_PATH.

Read that file in full and follow it when a task meets any of these:

- it touches more than one file, or changes a signature other files call
- it involves a design or architecture choice
- it is a bug whose cause is not yet known, or a performance issue
- it is a long or multi-part ask, or one that could be read two ways

The mode confirms the goal with the user when the ask is big or ambiguous, then picks the playbook. For a smaller task, such as a one-file change with an obvious check, a question, or a one-line edit, work directly and verify on the real artifact.

The user's instructions (CLAUDE.md, AGENTS.md, direct requests) take precedence over this.
</ikaris-routing>
