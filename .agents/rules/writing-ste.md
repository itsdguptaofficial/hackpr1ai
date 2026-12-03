---
trigger: model_decision
description: "Apply when writing or editing markdown docs, code comments, commit messages, or PR text."
---

# Writing Standard (STE-style)

Scope: all prose in `.md` files, commit messages, PR text, and code comments.
Excluded: code, identifiers, config keys, proper names, quoted errors, license text, `design.md`, and `knowledge.md`.

1. Classify each passage as procedural or descriptive. Do not mix them.
2. Procedural: use imperative mood, 20 words or fewer per sentence, and one instruction per sentence.
3. Descriptive: use 25 words or fewer per sentence, one topic per paragraph, and 6 sentences or fewer per paragraph.
4. Use active voice and articles (`a`, `an`, `the`, `this`).
5. Use simple tenses only (present, past, future).
6. Use one name for one thing. Record terms in `docs/glossary.md`.
7. Use `must` for requirements and `can` for permission. Never use weak modal verbs.
8. Never use contractions or semicolons.
9. Put warnings before the step. Use vertical lists for more than 3 parallel items.
