---
trigger: model_decision
description: "Apply when you choose libraries, install packages, or set up the project structure."
---

# Stack Rules

- Languages: HTML5, CSS3, JavaScript (ES6+), and JSON.
- Frameworks: none.
- Package manager: none.
- Database and hosting: client-side `localStorage` with `data/seed.json` on static hosting.
- Lint and format: none.
- Allowed libraries: only those listed in `knowledge.md`. All others are forbidden.
- New dependencies: must be in `knowledge.md` and approved by the user.
- Output allow-list: `scripts/check_output.py` is the single source of the output allow-list. Do not copy the list here.
