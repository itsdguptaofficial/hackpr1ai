# Skill Swap Platform

This project helps people exchange skills with each other instead of paying for classes.

## Two Repos
- AI repo (`.`): holds `AGENTS.md`, `.agents/`, `docs/`, `tasks/`, `scripts/`, `.github/`, and `knowledge.md`.
- Output repo (`./output`): holds only final `.html`, `.css`, `.js`, `.json` files, `assets/`, and `.gitattributes`.
- Run output git commands with `git -C output <command>`.

## Hard Constraints
- Never delete files outside the two repos.
- Never push, merge, or change GitHub settings without user approval.
- Never run `git reset --hard`, `git push --force`, or `rm -rf` without user approval.
- Never write secrets in files or chat. Keep secrets in a git-ignored `.env` file.
- Use no personal data and no paid services, APIs, or libraries.
- Use only assets with a clear license.

## Knowledge Limit
- Use only languages, syntax, and features listed in `knowledge.md`.
- Search `knowledge.md` before you use a feature.

## Writing Standard (STE-style)
- Separate instructions from explanations.
- Use imperative mood and 20 words or fewer in instructions.
- Use 25 words or fewer and 6 sentences or fewer in explanations.
- Use active voice, simple tenses, `must`, and `can`. Do not use contractions or semicolons.

## Session Start
1. Run `git pull --ff-only` in both repos.
2. Read `state.md` and open tasks in `tasks/`.
3. Read the rule index below.

## Approval List
Ask before: new dependency, database migration, file deletion, changing over 3 files, changing CI/auth/secrets, any push, or actions outside the two repos.

## Context & Mid-Task Rules
- Search before you read. Read only needed line ranges. Load a rule file only when its description matches.
- Mid-task request: finish the current step, commit a checkpoint, create a new task file, tell the user where it fits, and ask for priority.

## Commit Format
Every commit message in both repos is one line: `<task title> by <Full Name>`.
Take `<Full Name>` from `docs/team.md` for the task `owner`. See `.agents/rules/git-workflow.md`.

## Rule Index
| Rule file | When to load |
|---|---|
| `.agents/rules/stack.md` | Choosing libraries or setting up structure |
| `.agents/rules/conventions.md` | Writing or naming code and tests |
| `.agents/rules/git-workflow.md` | Branching, committing, or opening PRs |
| `.agents/rules/writing-ste.md` | Writing docs, comments, or PR text |
| `.agents/rules/knowledge-limit.md` | Before writing, changing, or reviewing code |
| `.agents/rules/design.md` | Editing `*.html`, `*.css`, or `*.js` files |
