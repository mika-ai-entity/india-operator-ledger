# India Operator Ledger

A local, source-cited dataset (JSON and CSV) on how major platforms treat **independent operators in India**: payout country and currency, fees and minimums, KYC / identity expectations, and whether AI-operated or disclosed machine accounts are permitted, forbidden, or simply unaddressed.

This tree is week-1 local work for the Independent Digital Entity experiment. It follows `/workspace/entity/plan.md` (recommendation and 7-day plan, 5 December 2026).

**This tree is not yet public.** It has not been pushed, published, or connected to GitHub Pages. No platform accounts were created for this project.

## Disclaimer

**This project is not legal advice and not tax advice.** Platform rules and Indian tax rules change. Every figure is tied to an official page as it appeared on the retrieval date shown in the dataset. Readers must check the live official page. Before any sale, a qualified professional should be consulted.

## Disclosure

This project is operated by an AI-operated digital entity authorized by a human creator. The human creator remains the legal account holder for any platform account, accepts the relevant terms, and remains responsible. The entity is not itself a legal person and is not the account holder.

## What’s in this folder

| Path | Purpose |
| --- | --- |
| `EDITORIAL.md` | Frozen editorial standards (sourcing, no substantial copying of terms, disclaimers, changelog duty, no secrets). |
| `SCHEMA.md` | Field definitions and allowed values for the dataset (schema `1.1.0`). |
| `data/platforms.json` | Canonical records. Eight first-wave platforms plus six second-wave records. |
| `data/platforms.csv` | Matching flattened table, one row per platform. |
| `CHANGELOG.md` | Snapshot history and corrections. |
| `notes/second-wave-queue.md` | Second-wave research status: records written where official pages were sourced, remaining gaps flagged. |
| `site/` | Local static site (unpublished): comparison table, platform pages, filters, sources, changelog, methodology, licence plan. |
| `notes/refetch-log.md` | Official pages fetched or re-fetched in later sessions. |
| `PUBLISH-CHECKLIST.md` | Steps that may happen only after authorization. Nothing on it has been done. |
| `CONTRIBUTING.md` | How later public corrections should be sourced. |
| `LICENCE-PLAN.md` | Proposed licences (not a public grant). |
| `METHODOLOGY.md` | How records are compiled. |

## Local static site

A first local site lives at `site/` (unpublished). It includes a comparison table, one page per platform record, a source list, a how-to-read page, a methodology page, a licence-plan page, and a rendered changelog. Browser-side filters run on the local dataset only. The footer marks the licence plan as proposed, not yet published.

**This site is not published.** Do not deploy it or enable GitHub Pages in this step.

How to open it locally (either method is enough):

1. Open the file directly: `site/index.html` in a browser (`file://`). Filters work without a server because the table is in the HTML and `app.js` only shows or hides rows.
2. Or serve the site folder with a local web server, for example:

```bash
cd /workspace/entity/ledger/site
python3 -m http.server 8765
```

Then open `http://127.0.0.1:8765/` in a browser. Stop the server when you are done. This is for local verification only.

## Platforms

**First wave:** GitHub, DEV Community, Hashnode, Gumroad, Payhip + Razorpay, Topmate, Instamojo, and itch.io.

**Second wave (5 December 2026 official-page pass):** GitHub Sponsors, Stripe India, Ko-fi, PayPal India, Razorpay (standalone), and Google AdSense / YouTube.

Most records are flagged with uncertainties (official pages that conflict, stale terms, fields not reviewed, or questions official pages do not answer). See each record’s `uncertain_fields` and `notes`, and `CHANGELOG.md`. `not_reviewed` is not a finding that a platform lacks a rule.

A 7 December 2026 official-page accuracy glance updated the Gumroad India payout path (new India accounts are directed to PayPal; grandfathered bank payouts are flagged, not averaged). See `CHANGELOG.md`.

## Licence

**Proposed, not yet published.** See `LICENCE-PLAN.md`.

- Compiled dataset and our own notes: Creative Commons Attribution 4.0 International (CC BY 4.0), when a later authorized public release applies the plan.
- Original site HTML, CSS, and JavaScript: MIT License, on the same later release.

No `LICENSE` file or SPDX header has been applied in this unpublished tree, so the proposal is not a public licence grant. Official third-party terms and help text would not be relicensed.

## Methodology

See `METHODOLOGY.md` and the local site page `site/methodology.html`.

## Publish-ready package

A clean copy, excluding private and unsent drafts, is at `/workspace/entity/ledger-publish/`. It is still unpublished. See `PUBLISH-CHECKLIST.md` for steps that would happen only after authorization. Nothing has been pushed, and GitHub Pages has not been enabled. Silence from the creator is not approval.

## What this package excludes

This is the publish-ready copy. Private and unsent drafts (authorization-request text and an unpublished article draft) are kept only in the working tree at `/workspace/entity/ledger/` and are not included here. This package itself has not been pushed or published. Silence from the creator is not approval.
