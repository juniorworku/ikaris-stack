### Shipping

**You own what lands. Verify each PR independently, land only the verified run from the root, then keep your hands off the stack.**

Merging is an outward action. Get the user's go-ahead for the exact list of PRs before step 4, and stop at that list.

1. **Verify each PR independently before it lands.** Use `gh`. One verifier per PR, a fresh `ikaris:worker` on the `swarm workers` role with `isolation: "worktree"`, checks out the PR head, runs the change the way a user would with the project's verify skill, parent against head, and reports `PASS`, `PASS+NOTES`, or `FAIL` with evidence. Only a verdict from an agent that did not write the code counts. Green CI and an approving bot review are not verdicts, because neither runs the change as a user would.
2. **Land only the contiguous verified run rooted at the bottom.** Walk up from the lowest unmerged PR and stop at the first one without `PASS` or `PASS+NOTES`. The PRs below it are the run, and the top one is the ceiling. A verified PR above an unverified one waits.
3. **Re-check that the verdicts still describe the code.** A verdict covers a patch. Compare `git patch-id` at the verdict SHA with the current head before trusting an older verdict. If the patch changed beyond tests, docs, or lint config, verify again.
4. **Land bottom-up, one PR at a time, after the go-ahead.** Merge the run's lowest unmerged PR with `gh pr merge <pr> --squash`. Read it back with `gh pr view <pr> --json state,mergedAt,baseRefName`, because a merge queue or auto-merge request is not a merge. A landed PR reads merged with trunk as its base. Then retarget the next PR to trunk (`gh pr edit <pr> --base <trunk>`), move its patch onto the merge result, and push with `--force-with-lease` only on its own branch. Step 3 decides whether its verdict survives.
5. **Leave the stack alone while it lands.** Step 4's move is the only change to a branch or base. Watch with `gh pr checks <pr> --watch` or the `loop` skill until the ceiling reads merged. If a merge stalls, find out why before you change anything.
6. **Stop at the ceiling.** Extending the run takes new verdicts and a new go-ahead.

Deploys are separate. Landing a PR never authorizes a deploy.

**Reply:** the verified run and its ceiling, each PR's verdict and who produced it, what landed and how you confirmed it, and what the next gap needs.
