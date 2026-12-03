---
trigger: glob
globs: "*.html, *.css, *.js"
description: "Design tokens and UI rules for the UI files."
---

# design.md: Skill Swap

Build rules for a coding agent. Version 1, 3 December 2026.

**Labels:** `Fact` from the project files · `Observed` seen in a supplied reference · `Rec` design recommendation, not yet approved · `TBD-n` open, see section 14.

Everything in sections 3 to 13 is `Rec` unless labelled otherwise. If a rule here conflicts with a `Fact`, follow the `Fact` and report the conflict.

**Index:** 1 Project · 2 References · 3 Direction · 4 Brand · 5 Type · 6 Color · 7 Layout · 8 Components and states · 9 Icons and imagery · 10 Responsive · 11 Accessibility and interaction · 12 Laws of UX · 13 Do not · 14 TBD

## 1. Project (`Fact`, from `info.md`)

- **Product:** Skill Swap Platform, a responsive web app where people exchange skills instead of paying for classes.
- **Audience:** students on one campus, 18+. Roles: Visitor, Student, Admin.
- **Core journey:** sign up → add offered skills, wanted skills and availability → view mutual matches → send request → partner accepts or rejects → meet → complete → both review. Reports go to an admin queue.
- **Stack:** HTML, CSS, JavaScript, JSON only. `info.md` also recommends no frameworks or external libraries, hash-based views, `data/seed.json` plus `localStorage`.
- **Request statuses:** Pending, Accepted, Rejected, Cancelled, Completed.
- **Constraints:** pages load in under 2 s; client validation; clear status and empty states; WCAG 2.2 AA aims; browser-only prototype whose auth, roles and bans are not secure.
- **Judging:** core flow 30%, role workflows 20%, data model and validation 20%, UI clarity and responsiveness 20%, bonus and polish 10%.

## 2. References

| File | Access | Use |
|---|---|---|
| `info.md` | Read | Requirements |
| `DesSys.txt` | Read | Background on design systems and generic AI-looking patterns |
| `1796299538080_image.png` (736×1238) | Viewed; 5 background pixels sampled | Visual reference |
| `research.md` (cited by `info.md`) | **Not supplied, not inspected** | None |

No image folder, repository, logo or font file was supplied.

### 2.1 `1796299538080_image.png`: a fashion shop home page branded "GAZU"

| `Observed` | Interpretation | Decision |
|---|---|---|
| Warm light grey grounds (sampled `#E1E0DC`, `#E4E3DF`, `#F6F5F3`) with near-black bands (`#000000`, `#0D0D0D`) | Warmth and strong contrast without decoration | **Adapt:** warm paper background, near-black ink |
| Photography and interface are monochrome | Restraint lets content and type lead | **Adapt:** neutral interface; one color reserved for mutual matches |
| Very large, heavy, wide sans-serif wordmark filling the hero | Type can carry identity | **Adapt:** heavy headline face; large size on landing only |
| Cut-out model overlapping the giant wordmark | The page's signature composition | **Reject:** belongs to that design, and we have no such asset |
| Rectangular solid black button beside an underlined text link | Clear primary and secondary rank | **Adopt** the ranking; secondary is defined in 8.1 |
| Dark band with three categories: portrait, title, two lines, link | Compact, scannable entry points | **Adapt** into skill category rows |
| Thin outline icons | Quiet, consistent icon voice | **Adopt** outline style |
| Four-column product grid with image cards | Browsing by picture | **Adapt:** listing rows led by skill and person; photos are optional |
| Letterspaced stacked small text; "NEW SEASON" line above a headline | Editorial decoration | **Reject:** hard to read; `DesSys.txt` names eyebrow titles as a generic signal |
| Row of four selling points with icons | Shop reassurance | **Reject:** no product claims to support it; also named in `DesSys.txt` |
| Utility top bar, cart, wishlist hearts | Shop features | **Reject:** not in scope |

Text inside the image (brand, offers, dates) is reference content only. Never copy it.

### 2.2 `DesSys.txt`: transcript of a design-system talk

It does not mention the GAZU image. Points used as background: a product should be recognisable with the logo covered (07:58); watch for decorative eyebrow titles, gradients and monospace, pill-badge rows, emoji used as icons, generic mascots and repeated layouts (05:45 to 08:13); competing actions can be handled with progressive disclosure (07:47); a design system covers logo, type, color, buttons, icons, photos and illustration (11:19 to 11:32).

## 3. Direction: "Two-Sided Noticeboard"

A plain, editorial campus noticeboard: warm paper, black ink, firm rules, and one signature structure, the **swap block**, which always shows both sides of an exchange.

**Reason:** the product's value is a two-way fit and a traceable request. The swap block makes the fit readable at a glance, and the quiet palette lets match and status stand out. It borrows the reference's contrast and type weight without becoming a shop.

**Check:** with the name covered, a screen should still be recognisable by the swap block and the single match blue.

## 4. Brand

No logo exists (`TBD-1`). Use a **temporary text wordmark**.

| Rule | Value | Use |
|---|---|---|
| Text | `SKILL SWAP` (from the brief title; final name `TBD-2`) | Header, auth screens |
| Style | `--font-heading`, 800, uppercase, letter-spacing `0.02em`, one line | Echoes the reference's weight |
| Symbol | None. `TBD-1` | Do not draw one |
| Clear space | At least the cap height on all sides | Keeps nav from crowding it |
| Minimum size | `font-size: 1rem` (16px) | Legibility on phones |
| On light | `--color-text` on `--color-page` or `--color-surface` | |
| On dark | `--color-on-ink` on `--color-ink` | |
| Never | On photos, in match blue, with gradient, stretched or outlined | Protects contrast and the meaning of blue |
| Favicon | Temporary: white `S` on `--color-ink`. `TBD-1` | |

## 5. Typography

| Role | Font | Fallback | Reason |
|---|---|---|---|
| Heading | **Archivo** (700, 800) | `Arial, Helvetica, sans-serif` | Sturdy grotesque that gives the reference's weight. It is not claimed to be the reference font |
| Body | **Source Sans 3** (400, 600) | `"Segoe UI", system-ui, sans-serif` | Open shapes for forms, lists and small text |

Self-host WOFF2 files with their license (both are published under the SIL Open Font License; verify the downloaded copy). Use `font-display: swap`. The files are not supplied; fallbacks must work.

### Five-step scale

| Step | Size / line height | Font, weight | Where |
|---|---|---|---|
| `display` | `clamp(2.5rem, 6vw, 4.5rem)` / 1.05 | Heading 800 | Landing headline; admin stat numbers |
| `title` | `2rem` / 1.15 (`1.625rem` below 600px) | Heading 700 | One `h1` per app view |
| `heading` | `1.25rem` / 1.3 | Heading 700 | Sections, card titles, skill names, dialog titles |
| `body` | `1rem` / 1.5 | Body 400 (600 for emphasis, buttons) | Text, inputs, buttons, nav |
| `small` | `0.875rem` / 1.45 | Body 400 or 600 | Help, errors, metadata, status labels |

No text below `small`. Sentence case everywhere except the wordmark. Visual step and HTML heading level are separate; keep levels in order.

## 6. Color

Light theme only (dark theme `TBD-3`).

```css
:root {
  --color-page: #F4F3F1;
  --color-surface: #FFFFFF;
  --color-sunken: #E7E6E2;
  --color-ink: #111111;
  --color-text: #111111;
  --color-text-muted: #55534F;
  --color-on-ink: #FFFFFF;
  --color-border: #D5D3CE;
  --color-border-strong: #77746E;

  --color-primary: #111111;
  --color-primary-hover: #33322F;
  --color-primary-pressed: #000000;
  --color-disabled-bg: #E7E6E2;
  --color-disabled-text: #5F5D58;

  --color-match: #1F3FD1;
  --color-match-bg: #E5E9FB;
  --color-focus: #1F3FD1;
  --color-focus-on-ink: #9DB0FF;

  --color-success: #17663A;
  --color-success-bg: #E3F1E8;
  --color-warning: #7A4B00;
  --color-warning-bg: #FBEFD6;
  --color-error: #A8201A;
  --color-error-bg: #FBE7E5;

  --font-heading: "Archivo", Arial, Helvetica, sans-serif;
  --font-body: "Source Sans 3", "Segoe UI", system-ui, sans-serif;

  --space-1: .25rem; --space-2: .5rem; --space-3: .75rem; --space-4: 1rem;
  --space-5: 1.5rem; --space-6: 2rem; --space-7: 3rem; --space-8: 4rem; --space-9: 6rem;

  --radius-control: 2px;
  --border-width: 1px;
  --target-size: 2.75rem;
  --content-max: 70rem;
  --form-max: 35rem;
  --text-max: 68ch;
  --shadow-overlay: 0 8px 24px rgb(0 0 0 / .18);
  --motion-fast: 120ms;
  --motion-base: 200ms;
}
```

| Token | Role and reason |
|---|---|
| `page` | Warm off-white ground, adapted from the reference; softer than white |
| `surface` | Cards, inputs, dialogs; separates content from the page |
| `sunken` | Avatar fallback, neutral status, secondary regions |
| `ink` / `text` | Main text and dark bands; strongest reading contrast |
| `text-muted` | Metadata and help; still readable on all grounds |
| `on-ink` | Text on ink and on solid error |
| `border` | Decorative dividers only |
| `border-strong` | Input and secondary control edges, which must be visible |
| `primary*` | Main action; black keeps blue free for meaning |
| `disabled*` | Unavailable controls |
| `match`, `match-bg` | **Only** mutual matches |
| `focus*` | Keyboard focus ring |
| `success*` | Accepted, saved |
| `warning*` | Pending, caution, warn action |
| `error*` | Rejected, validation failure, destructive action |

### Contrast (calculated)

| Foreground on background | Ratio |
|---|---|
| text on page / surface / sunken | 17.0 / 18.9 / 15.1 |
| text-muted on page / surface / sunken | 6.9 / 7.7 / 6.1 |
| on-ink on ink / primary-hover | 18.9 / 12.8 |
| match on page / surface / match-bg | 7.0 / 7.8 / 6.5 |
| success on success-bg | 6.0 |
| warning on warning-bg | 6.5 |
| error on surface / page / error-bg | 7.3 / 6.6 / 6.1 |
| disabled-text on disabled-bg | 5.3 |
| border-strong on page / surface / sunken (non-text, needs 3) | 4.2 / 4.7 / 3.7 |
| focus-on-ink on ink | 9.1 |

Require 4.5:1 for text and 3:1 for control edges, icons that carry meaning and focus rings. Do not use `border-strong` for body text. Recheck any new pair.

## 7. Layout

- Spacing uses `--space-*` only (4px base).
- Page content: centred, max `--content-max`; side padding `--space-4` (phone), `--space-6` (600px+).
- Forms max `--form-max`; running text max `--text-max`.
- Section gap `--space-7`; card padding `--space-4`; field gap `--space-4`.
- Corners: controls and cards `--radius-control`; images and bands square.
- Separate with 1px borders and space. Shadow only on dialogs, filter sheet and toast.

### Routes and major regions

Route names are `Rec`.

| Route | Role | Regions, top to bottom | Primary action |
|---|---|---|---|
| `#/` | Visitor | Header; headline with example swap block; how it works as an ordered list; skill category rows | Sign up |
| `#/browse` | All | Search; category; filters; result count; listing list | Search |
| `#/user/:id` | All (public profiles; private hidden from visitors and search) | Identity and trust summary; offered; wanted; availability; reviews; report | Send request |
| `#/signup`, `#/login` | Visitor | Wordmark; form; prototype notice | Create account / Log in |
| `#/profile` | Student | Completion checklist; details; offered; wanted; availability; privacy; delete account | Save |
| `#/matches` | Student | Mutual matches with reasons; link to browse | Send request |
| `#/requests` | Student | Incoming / Outgoing tabs; status filter; request list | Accept, Confirm completion or Write review |
| `#/admin/reports` | Admin | Queue by status; report detail; actions; history | Review report |
| `#/admin/stats` | Admin | Total users, active swaps, completed swaps, popular skills | None |
| `#/privacy` | All | Privacy notice | None |

**Navigation:** Visitor: Browse, Log in, Sign up. Student: Matches, Browse, Requests, Profile, Log out. Admin: Reports, Stats, Log out. Mark the current item with `aria-current="page"`, heavier weight and a 3px underline. Show "Reset demo data" in the footer with a confirmation dialog.

## 8. Components and states

### 8.1 Buttons

Base: min height `--target-size`, padding `0 --space-5`, `body` 600, radius `--radius-control`, 2px border, sentence case, verb-first label.

| State | Primary | Secondary |
|---|---|---|
| Default | `primary` fill and border, `on-ink` text | Transparent fill, `ink` 2px border, `text` |
| Hover | `primary-hover` fill and border | `sunken` fill |
| Focus (`:focus-visible`) | 3px `focus` outline, 2px offset | Same |
| Pressed | `primary-pressed`, `translateY(1px)` | `border` fill, `translateY(1px)` |
| Disabled | `disabled-bg` fill and border, `disabled-text` | Transparent, `border` edge, `disabled-text` |
| Loading | Keep width; spinner plus "Saving…" style label; `aria-disabled="true"`; ignore repeat clicks | Same |

- One primary button per view or per card group.
- **Destructive** variant (confirm ban, remove listing, delete account): `error` fill, `on-ink` text, only inside a confirmation dialog. Hover and pressed: `filter: brightness(.9)`.
- **Text link:** underlined, `text` color; thicker underline on hover.
- On ink bands: primary becomes white fill with ink text; focus uses `focus-on-ink`.
- Explain a disabled button in visible text next to it.

### 8.2 Swap block (signature)

Two equal panels and a swap icon between them.

```
[ You teach        ]  ⇄  [ Asha teaches     ]
[ Python · level   ]     [ Guitar · level   ]
```

- (`⇄` above is a diagram; render the SVG icon.)
- Always label both sides in words. Mark icon `aria-hidden="true"`.
- Used in: landing example (label it "Example"), match card, request form, request card, review screen.
- Mutual: `match-bg` panels, 2px `match` border, link icon and text "Mutual match".
- Not mutual: `surface` panels, `border`. Never use blue.
- Below 600px: stack vertically; icon rotates 90°.

### 8.3 Other components

| Component | Contents and rules |
|---|---|
| Match card | Avatar, name, swap block, one-sentence reason, overlapping availability, trust summary, "Send request". Ranking weights `TBD-4` |
| Listing row | Skill (`heading`), category, level "self-declared", person, coarse location if given, availability, link to profile |
| Filter bar | Search and category visible; level, availability, location behind "Filters" with active count; "Clear filters" |
| Form field | Visible label above; help below label; input min `--target-size`, `border-strong`, `surface`; error below in `error` with icon and `aria-describedby`; keep typed values after errors |
| Request form | Swap block, proposed time, session mode in message (`info.md` default), message |
| Request card | Swap block, other person, proposed time, message, status label, dates, only the actions allowed for this user |
| Status label | Rectangle, `small` 600, icon plus word (table below) |
| Rating input | Radio group "1 star" to "5 stars", keyboard operable, optional comment |
| Trust summary | Average and count: "4.5 from 6 reviews". No reviews: "New". Reliability score formula `TBD-5`; badge criteria `TBD-6`; show neither until defined |
| Avatar | Square, initials on `sunken`, or small photo |
| Dialog | Native `<dialog>`; title states the action and name; Cancel focused first for destructive actions |
| Toast | Confirms an action in text; `role="status"`; do not put the only copy of important information here |
| Empty state | What is empty, why, one action. Example: "No mutual matches yet. Add another wanted skill." |
| Error state | What failed and how to recover; offer retry or reset for seed or storage failures |
| Admin report row | Reporter, target, reason, description, date, status, actions: Warn, Remove listing, Ban; note field; history |
| Stat block | Label plus number; popular skills as an ordered list |
| Prototype notice | "Prototype. Use made-up details and a test password." On signup and login |

| Status | Colors (text / background) | Icon | Actions shown |
|---|---|---|---|
| Pending | `warning` / `warning-bg` | clock | Receiver: Accept (primary), Reject. Sender: Cancel |
| Accepted | `success` / `success-bg` | check | Confirm completion; show contact details (`TBD-7`); Report |
| Rejected | `error` / `error-bg` | x | None |
| Cancelled | `text-muted` / `sunken` | ban | None |
| Completed | `on-ink` / `ink` | check-check | Review once; otherwise read-only |

Completion default (`info.md`): both participants confirm. Until then keep Accepted and show "1 of 2 confirmed" (`TBD-8`). No-show: offer Report, add no status (`TBD-9`).

### 8.4 Business rules in the UI (rules are `Fact`; presentation is `Rec`)

| Rule | Presentation |
|---|---|
| No self-request | No request button on own profile |
| Same skill and level cannot be offered and wanted | Inline error naming the skill |
| Only receiver accepts or rejects; sender cancels while pending | Render only permitted actions; also check in the validation module |
| Completed swaps cannot change | Read-only card |
| No duplicate pending request | Replace button with text "Request already pending" and a link to it |
| Banned users cannot log in or appear in search | Login message "This account is banned."; exclude from results |
| Deleting a skill keeps history | History shows the skill name plus "(removed)" |

Share contact details only after acceptance. Suggest meeting in a public place or online.

## 9. Icons and imagery

- **Icons:** outline, 24×24 grid, `stroke-width: 1.75`, round caps and joins, `fill: none`, `currentColor`. Sizes 20px and 24px.
- **Source:** copy individual SVGs from one set, suggested Lucide, inline, and keep its license note. No icon font or script.
- Pair icons with text. An icon-only control needs an accessible name and a 44px target.
- No emoji or text glyphs as icons.
- **Subject:** adult students teaching or practising a skill, with hands and the activity visible.
- **Mood:** calm, attentive, everyday campus; no posed studio fashion.
- **Treatment:** black and white for editorial images (adapted from the reference). User profile photos stay unaltered.
- **Crop:** 4:5 for editorial, 1:1 for avatars; keep face and activity inside the frame.
- **Rights:** use only images with usage rights and consent. Never present stock or generated people as real users.
- **Availability:** no project photos supplied (`TBD-10`). Default to initials and type; the layout must work with no photos. Compress, set `width`, `height` and `alt` (empty `alt` if decorative).
- **Illustration:** none by default. If a step needs explaining, draw a simple diagram from the swap block using the icon stroke. No mascot.

## 10. Responsive rules

| Width | Layout |
|---|---|
| Below 600px | One column. Student: top wordmark plus bottom bar (Matches, Browse, Requests, Profile) with icon and label; Log out in Profile. Visitor and Admin: top bar with wrapping text links. Filters open as a sheet. Card actions full width |
| 600 to 899px | Two-column lists; top navigation; swap block side by side |
| 900px and up | Content max `--content-max`; browse has filter column 16rem plus results; lists 2 columns; admin queue plus detail |

Test at 320, 360, 768 and 1280px and at 200% zoom. No horizontal page scroll. Stats table-like content reflows into rows. Bottom bar must not cover focused content (`scroll-padding-bottom`, safe-area inset).

## 11. Accessibility and interaction (aim: WCAG 2.2 AA)

- Semantic HTML: landmarks, real `button`, `a`, `label`, `fieldset`. Add a skip link.
- Full keyboard use; logical order; visible focus; never remove outlines without replacement.
- On hash view change: set `document.title` and move focus to the new `h1`.
- Targets: 44×44px preferred; never below 24×24 CSS px.
- Every input has a visible label. Placeholders are not labels. Mark optional fields "(optional)".
- On submit errors: summary at top, focus it, link to each field.
- Status and match never rely on color alone.
- Announce results with a live region: sent, accepted, saved, result count.
- Dialogs trap focus, close on Escape and return focus.
- Respond to input within 400ms. For slower work such as password hashing, show the loading state at once.
- Motion: only color, opacity and 1px press, using `--motion-*`. Under `prefers-reduced-motion: reduce`, remove transitions and spinner rotation (keep the "Saving…" text) and use no smooth scroll.
- Insert user text with `textContent`, never `innerHTML`.
- Re-render on the `storage` event without stealing focus or clearing a form.

## 12. Laws of UX

Source: [lawsofux.com](https://lawsofux.com/).

| Law | Interface decision |
|---|---|
| [Jakob's Law](https://lawsofux.com/jakobs-law/) | Familiar search-and-filter browse; Incoming / Outgoing request tabs |
| [Hick's Law](https://lawsofux.com/hicks-law/) | One primary action per view; advanced filters hidden until asked |
| [Fitts's Law](https://lawsofux.com/fittss-law/) | 44px controls; full-width card actions on phones; Accept and Reject separated by at least `--space-3` |
| [Law of Proximity](https://lawsofux.com/law-of-proximity/) | Skill, level and owner sit together within each swap side |
| [Law of Common Region](https://lawsofux.com/law-of-common-region/) | One border holds one exchange and its actions |
| [Law of Similarity](https://lawsofux.com/law-of-similarity/) | One status label shape and mapping everywhere |
| [Von Restorff Effect](https://lawsofux.com/von-restorff-effect/) | Blue treatment reserved for mutual matches |
| [Chunking](https://lawsofux.com/chunking/) | Profile split into details, offered, wanted, availability, privacy |
| [Goal-Gradient Effect](https://lawsofux.com/goal-gradient-effect/) | Honest checklist: "2 of 3 steps to see matches" |
| [Tesler's Law](https://lawsofux.com/teslers-law/) | The system computes the two-way fit and states why |
| [Doherty Threshold](https://lawsofux.com/doherty-threshold/) | Immediate pressed, loading and result feedback |
| [Postel's Law](https://lawsofux.com/postels-law/) | Trim input and ignore email case; display times and levels in one format |

## 13. Do not

- Eyebrow titles above headlines.
- Gradients, glows, glass effects, 3D blobs.
- Decorative monospace or widely letterspaced text.
- Pill-badge rows or rows of selling points.
- Emoji as interface icons; generic mascots.
- Invented testimonials, user counts, ratings, partner logos or research claims. Demo data is made up and labelled as demo.
- Walls of small links; two competing primary buttons.
- The same two-column section repeated down the landing page.
- Anything from GAZU: name, copy, photos, composition, cart, wishlist, prices, delivery claims.
- A drawn logo or symbol while `TBD-1` is open.
- Claims that the prototype is secure or the user is age-verified.
- Features excluded by `info.md`: chat, calendar sync, email or push notifications, payments, tokens, video calls, exact addresses, under-18 users, native apps.
- External frameworks or libraries.

Headline and example copy in this file is placeholder text pending owner approval (`TBD-11`).

## 14. Unresolved decisions

| ID | Owner must decide | Default until then |
|---|---|---|
| TBD-1 | Logo mark, final wordmark, favicon | Text treatment in section 4 |
| TBD-2 | Is the product name "Skill Swap" or "Skill Swap Platform", or another? | Show `SKILL SWAP` |
| TBD-3 | Is a dark theme needed? | Light only |
| TBD-4 | What ranks smart matches, and in what order? | Explain mutual fit and availability overlap; no score |
| TBD-5 | Reliability or reputation score formula | Show average and count, or "New" |
| TBD-6 | Badge names, criteria and artwork | No badges |
| TBD-7 | Which contact details are shared after acceptance? The data model lists only email as a contact field | Show email after acceptance, with notice at signup |
| TBD-8 | One or two completion confirmations? Where is each stored? The data model has one `completedAt` | Two; add per-participant confirmation fields |
| TBD-9 | Status for no-shows or failed accepted swaps | Report only |
| TBD-10 | Project photography: source, rights, consent | Initials and type only |
| TBD-11 | Landing headline and interface voice | Plain placeholder copy |
| TBD-12 | Skill levels and category list | Read from seed data; do not hard-code in styles |
| TBD-13 | Report status values and report reasons | "Open" and "Resolved"; short reason list for approval |
| TBD-14 | How "block" works; `info.md` mentions it but has no data or flow | Do not show Block |
| TBD-15 | Do earlier event limits (2 pages, static, no backend or auth, team of four, explain all code) apply? | Confirm before building; routes in section 7 may need to shrink |
| TBD-16 | Is a Node.js server allowed? | Browser only |
| TBD-17 | Session mode: online, in person or both | Both, stated in the message |
| TBD-18 | Approve fonts, palette and direction | Use as written |
