# Contributing

Follow these rules to keep all team members and agents aligned.

1. Commit `AGENTS.md` and `.agents/` to the AI repo. Do not keep project rules in a personal folder.
2. Check that personal global rules in `~/.gemini/` do not conflict with project rules.
3. Open a pull request with the label `agent-config` for any change to `AGENTS.md` or `.agents/`.
4. Use one task, one branch name, and one pull request in each repo that a task changes.
5. Pull before you start. Rebase on `main` before you open a pull request.
6. Record each design decision in `docs/decisions/`.
7. Format every commit message as `<task title> by <Full Name>` using `docs/team.md`.
8. Run `python scripts/check_output.py` before each pull request.
