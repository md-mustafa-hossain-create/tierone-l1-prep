# DeskTier — L1 Desktop Support Academy

A free, self-paced preparation app for entry-level in-house desktop support.

- Primary live site: https://desktier.web.app/
- Original URL: https://tierone-prep.web.app/
- Firebase project: `deskready-l1-2026`

## Source of truth

The current production website lives in **`deskready-site/public/`**. Start every
change here, including the embedded curriculum in `index.html`, the AI notes
service, standalone guides, and assets. This directory is a static website and
does not require a bundler.

The previous Python generator predates the live DeskTier improvements. It is
preserved in Git history. The current `build_app.py` validates the site and
synchronizes historical mirrors (`deskready-site/index.html`,
`academy-data.json`, and copies of `services/aiNotes.js`) **from** public;
it never overwrites production source files. Do not edit the mirrors directly.

To preview locally:
```sh
python -m http.server 8000 --directory deskready-site/public
```
Then open http://localhost:8000/.

To validate and sync the mirrors:
```sh
python build_app.py
node --check deskready-site/public/services/aiNotes.js
```

## Deployment

The intended deployment path is GitHub main → validation → Firebase Hosting
(DeskTier and TierOne legacy URL). Firebase Authentication, existing Firestore
data and rules are outside the Hosting deployment path. Never run a project-wide
Firebase deploy for website-only changes.

Before enabling automatic deployment, configure a dedicated Firebase Hosting
deployment credential in GitHub Actions secrets and verify the Hosting
configurations and full file manifest against production. Do not commit a
credential or a learner's private API key. The current client Firebase
configuration in the public HTML is already public on the deployed site.

Use Git history to review or revert website changes.
