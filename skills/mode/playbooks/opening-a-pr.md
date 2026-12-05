### Opening a PR

Invoked at the end of every other playbook that changes code.

Work on a feature branch (a git worktree off trunk when other work is in flight), and keep unrelated work out of it. Rebase into small, landable commits. Run the built-in `simplify` skill over the diff before the last commit, and the project's own checks (from its `CLAUDE.md`) after it.

Title: `type(scope): subject`, naming a real symbol when one carries the change. Body: a one-minute briefing under 40 lines with these `##` headings in order, dropping empty ones: `## Why`, `## What changed`, `## Scope`, `## Tradeoffs` (only rejected alternatives a reviewer would otherwise ask about), `## Blast Radius`, `## Verification`. End the body with the attribution line the session gives, if any.

Pushing and opening the PR are outward actions. Ask once, naming the branch and the base, then push and run `gh pr create` without `--draft`. Stack follow-ups by base branch. If `gh` is missing, say so, push only on the go-ahead, and hand back the branch name and the body so the user can open it in the browser. Opening a PR does not start a babysit.
