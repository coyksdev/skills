---
name: create-pr
description: Publish local repository changes to GitHub as a pull request. Use when the user asks to create, open, publish, push, or prepare a PR from local changes, including branch setup, staging, commit, push, and ready-for-review PR creation.
---

# Create PR

Publish local work to GitHub as a scoped pull request. Default to a ready-for-review PR unless the user explicitly asks for a draft PR.

Follow this repo's GitHub conventions in `docs/agents/issue-tracker.md`.

## Workflow

1. Confirm the repository state.
   - Run `git status -sb`.
   - Inspect the relevant diff before staging.
   - If the worktree contains unrelated or unclear changes, ask which files belong in the PR.

2. Choose the branch.
   - If already on a feature branch, stay there unless the user asks otherwise.
   - If on `main`, `master`, or the remote default branch, create `codex/{short-description}`.
   - Keep branch names lowercase and descriptive.

3. Stage intentionally.
   - Stage explicit file paths when the worktree is mixed.
   - Use `git add -A` only when the user has confirmed the whole worktree is in scope.
   - Never stage unrelated user changes silently.

4. Commit.
   - Use a terse commit message that matches the change.
   - If there is nothing to commit, stop and explain the current state.

5. Validate.
   - Run the most relevant checks available for the changed area.
   - If checks have already been run in this session, reuse those results unless the commit changes them.
   - If a check cannot run because of missing dependencies, auth, or environment, report that clearly.

6. Push.
   - Require `gh` to be installed and authenticated before GitHub operations.
   - Require an accessible GitHub remote.
   - Push with upstream tracking: `git push -u origin $(git branch --show-current)`.
   - Do not push until the intended scope is clear.

7. Open the PR.
   - Use `gh pr create` by default.
   - Use `gh pr create --draft` only when the user explicitly asks for a draft PR.
   - Use a real temporary markdown body file for multi-line PR descriptions so formatting renders correctly.
   - Include what changed, why it changed, user or developer impact, root cause for fixes, and validation performed.
   - Target the user-requested base branch if provided; otherwise target the remote default branch.

8. Report the result.
   - Summarize branch, commit, PR URL, base branch, draft or ready state, and validation.
   - Mention any skipped checks or follow-up required from the user.

## Safety Rules

- Never stage unrelated changes silently.
- Never push without a clean understanding of intended scope.
- Default to a ready-for-review PR unless the user explicitly asks for a draft PR.
- Stop if `gh` is unavailable, unauthenticated, or the repo has no accessible GitHub remote.
