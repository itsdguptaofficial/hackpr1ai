---
trigger: model_decision
description: "Apply when creating branches, committing changes, or opening pull requests in either repo."
---

# Git Workflow

- Default branch: `main` in both repos.
- Feature branches: `feature/short-name`. Use the same branch name in both repos for a shared task.
- Merge method: rebase and merge. Required reviews: `0`. PR size: no limit.
- CI: AI repo runs `docs-check`. Output repo has no CI. Run `scripts/check_output.py` locally before each PR.
- Keep AI repo and output repo commit histories separate.

## Commit Format
Every commit message, in both repos, is exactly this one line:
`<task title> by <Full Name>`
1. Copy the `title` field of the task file.
2. Take `<Full Name>` from `docs/team.md` for the `owner` username.
3. Use one space before and after `by`.
4. Use one line only. Add no prefix, type, scope, body, trailer, emoji, or period.
5. Write each task title as an STE-style instruction.
