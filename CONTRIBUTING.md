# Contributing to TierOne

Thanks for helping improve **TierOne**! Please follow these guidelines so user progress and saved study notes remain safe.

## Source Files vs. Built Files
- Edit **`build_app.py`**, **`services/aiNotes.js`**, or **`academy-data.json`**.
- Do **not** manually edit `deskready-site/public/index.html` or the generated SEO pages—run `python build_app.py` to regenerate them.

## Zero-Data-Loss Rules
1. Never rename, delete, or reassign existing internal topic IDs (`D01`–`D45`).
2. Never change `localStorage` keys (`l1-desktop-academy-state-v2`, `l1-academy-note-history-v1`, `l1-academy-ai-config`, `l1-academy-notes-gemini-key`, `l1-academy-notes-gemini-model`) or the Firestore `academy_progress/{uid}` schema without a backward-compatible migration.

## Gemini API Guidelines
- Never reintroduce deprecated `gemini-2.5-flash` or deprecated sampling parameters (`temperature`, `top_p`, `top_k`).
- Route Gemini requests through `window.TierOneAiNotes` (`services/aiNotes.js`) so the free-tier fallback chain (`gemini-4-hydrogen` → `gemini-3.8-flash` → `gemini-3.5-flash-lite`) and thought-part filtering stay consistent.
- Never commit API keys, `.env` files, or credentials.

## Before Opening a PR
1. Run `python build_app.py` and confirm zero errors.
2. Run `node --check deskready-site/public/services/aiNotes.js` and verify inline script syntax.
3. Verify both dark and light modes, plus mobile (`375px`) and desktop (`1280px+`) layouts.
