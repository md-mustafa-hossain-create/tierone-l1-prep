# Contributing to DeskTier

- Edit the canonical website in `deskready-site/public/`; keep existing topic
  IDs, localStorage keys, Firestore document paths and progress schema stable.
- Run `python build_app.py` to sync the mirrors, then
  `node --check deskready-site/public/services/aiNotes.js`.
- Test the affected workflow in desktop and phone sizes, in light and dark themes.
- Do not add credentials or learner data to Git. Do not deploy Firestore or Auth
  as part of a website change.
- Use a review branch for larger changes; merge only after testing.
