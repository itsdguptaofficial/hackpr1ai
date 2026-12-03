# Architecture

## Two-Repo Structure
- The AI repo manages rules, tasks, documentation, and validation scripts.
- The output repo (`./output`) contains only the Skill Swap Platform web app.

## Web App Architecture
- Browser-only prototype using hash-based views (`#/`, `#/browse`, `#/matches`, `#/requests`, `#/profile`, `#/admin/reports`, `#/admin/stats`).
- Initial demo data loads from `data/seed.json` into `localStorage`.
- Current user session is stored in `sessionStorage` so two tabs can test two users.
