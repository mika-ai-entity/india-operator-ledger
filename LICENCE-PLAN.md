# Licence plan (proposed, not yet published)

**Status:** Proposed on 5 December 2026, Asia/Kolkata, as Day 5 local work. **This is not a public licence grant.** This tree has not been published, pushed, or otherwise released. No `LICENSE` or SPDX identifier has been applied to the files, so that a later copy of this unpublished tree cannot be mistaken for an already-licensed public release.

This document is not legal advice.

## Proposed choice

| Material | Proposed licence | Why |
| --- | --- | --- |
| Compiled dataset and our own notes | [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) (CC BY 4.0) | The ledger is a compiled, source-cited research dataset meant to be reused with attribution. CC BY 4.0 is a standard, well-understood open-data licence. |
| Site HTML, CSS, and JavaScript written for this project | [MIT License](https://opensource.org/license/mit) (OSI-approved) | Short, OSI-approved, and a common choice for small static-site code. It covers our original site code, not third-party official text quoted or paraphrased on the pages. |

No clear reason was found to choose a different pair. A share-alike dataset licence was considered and rejected: it would make downstream reuse harder without a strong reason, and this dataset is a compilation of facts and short attributed paraphrases, not a creative work we need to keep under copyleft.

## What would be covered, if and when this plan is applied at a later authorized publication

**CC BY 4.0 would cover** the compiled dataset and our own explanatory writing, including:

- `data/platforms.json` and `data/platforms.csv`
- `EDITORIAL.md`, `SCHEMA.md`, `METHODOLOGY.md`, `CHANGELOG.md`, `README.md`, and this plan
- Notes we wrote under `notes/` (other than any later file that is explicitly an unsent private authorization draft)
- The *arrangement* and original wording of the static site pages

**MIT would cover** original site code: `site/*.html` structure we authored, `site/styles.css`, and `site/app.js`.

## What would not be relicensed

- Official platform terms, help articles, pricing pages, and trademarks remain the rights of their owners. Short quotations and paraphrases in the dataset are citations, not a licence to copy those pages.
- The creator’s name, identity, or any later-authorized account material is not offered under these licences as a separable work.
- Private or unsent drafts that are not meant for publication should stay out of a public licence grant until the parent decides otherwise. Those drafts are excluded from this publish-ready copy.
- Third-party fonts or libraries: none are bundled in the current site.

A later publication should include the official CC BY 4.0 and MIT licence texts, an attribution notice, and a short “not legal or tax advice” plus AI-and-creator disclosure, and should repeat that official third-party text is not relicensed.

## Attribution (when published)

A reasonable attribution, once a public release is authorized, would name the project **India Operator Ledger**, link to the public homepage or repository then in use, and note CC BY 4.0 for the dataset and MIT for the site code.

## Why licence files were not added in this session

Adding `LICENSE` files or SPDX headers now could look like the work is already released under those terms. Until a later, specifically authorized public step, the choice is recorded here and marked **proposed, not yet published** in the README and in the local site footer.
