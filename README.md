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

## Continuous deployment

GitHub Actions is the release path. Every push to `main` that changes the public
website or Hosting configuration is validated, deployed to temporary preview
channels, and checked byte-for-byte before publishing to both DeskTier and
the original TierOne URL. Workflow-only changes and a manually started run
exercise the preview without releasing to production.

[View deployment runs](https://github.com/md-mustafa-hossain-create/tierone-l1-prep/actions/workflows/firebase-hosting.yml).

The workflow uses keyless Google Workload Identity Federation restricted to this
repository's main branch and deployment workflow. No long-lived Google key is
stored on GitHub. Firebase Authentication, Firestore data, rules and the default
redirecting Hosting site are not deployed by this workflow.

For future changes:

1. Pull `main` and edit the canonical files in `deskready-site/public/`.
2. Run `python build_app.py` and `python tools/check-site.py`.
3. Commit and push to GitHub, or merge a tested branch into `main`.
4. Watch GitHub Actions for the completed release and verify the live website.

If a preview fails, no production release is attempted. Revert a problematic
change in Git to restore the preceding source version. Do not directly change
production files in Firebase or deploy the entire project.

Never commit credentials or learner data.
