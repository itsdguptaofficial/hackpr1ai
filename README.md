# Skill Swap Platform (AI Repo)

This repository holds all control files, rules, documentation, tasks, and validation scripts for the Skill Swap Platform.

## Two-Repo Layout
- **AI repo (`.`):** holds `AGENTS.md`, `.agents/`, `docs/`, `tasks/`, `scripts/`, `.github/`, and `knowledge.md`.
- **Output repo (`./output`):** holds only the final website files (`.html`, `.css`, `.js`, `.json`), `assets/`, and `.gitattributes`.
- The AI repo `.gitignore` ignores `./output`. Keep the two commit histories separate.

## Local Setup
1. Serve `./output` over localhost: `python -m http.server 8080 -d output`
2. Open `http://localhost:8080/` in your browser.
3. Do not open `output/index.html` as a `file://` URL because `fetch("data/seed.json")` requires HTTP.

## Data Model (`output/data/seed.json`)
- `users`: id, name, email, passwordHash, salt, bio, location, role, isPublic, isBanned, consent18At, createdAt
- `skills`: id, name, category, isActive
- `offered`: id, userId, skillId, level, description, isActive
- `wanted`: userId, skillId, desiredLevel
- `availability`: userId, dayOfWeek, startTime, endTime
- `swapRequests`: id, senderId, receiverId, offeredSkillId, wantedSkillId, proposedTime, message, status, createdAt, respondedAt, senderConfirmedAt, receiverConfirmedAt, completedAt, cancelledBy
- `reviews`: id, swapId, reviewerId, revieweeId, rating, comment, createdAt
- `reports`: id, reporterId, targetUserId, targetListingId, reason, description, status, createdAt, resolvedBy, resolvedAt
- `moderationActions`: id, adminId, targetUserId, type, note, createdAt

## Demo Script (3-5 Minutes)
1. **Visitor:** Open `#/`, browse `#/browse`, filter by category, and view a public profile.
2. **Student (two tabs):** Log in as `aarav@campus.demo` (`demo-pass-1`) in Tab 1 and `diya@campus.demo` (`demo-pass-2`) in Tab 2.
3. **Swap lifecycle:** Send a request from `#/matches`, accept in Tab 2, confirm completion in both tabs, and leave a 5-star review.
4. **Admin:** Log in as `admin@campus.demo` (`demo-admin-pass`), review `#/admin/reports`, ban a user, and check `#/admin/stats`.
