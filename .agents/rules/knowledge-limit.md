---
trigger: model_decision
description: "Apply before you write, change, or review any code."
---

# Knowledge Limit

`knowledge.md` in the AI repo root lists the code that the developer understands.

1. Use only languages, syntax, tags, properties, functions, and libraries that `knowledge.md` lists.
2. Search `knowledge.md` before you use a feature. If it is not listed, do not use it.
3. If a task needs an unlisted feature, stop. Tell the user, offer an alternative from `knowledge.md`, and create a task for the gap.
4. This limit applies to all code in the output repo with no exception.
5. Only `scripts/check_docs.py`, `scripts/check_output.py`, and `.github/workflows/docs-check.yml` are exempt.
