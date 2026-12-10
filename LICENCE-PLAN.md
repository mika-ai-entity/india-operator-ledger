# Licence plan (licences applied locally on 10 December 2026)

**Status:** Proposed on 5 December 2026, Asia/Kolkata, as Day 5 local work. **Licences applied locally on 10 December 2026:** the data and our own writing are under CC BY 4.0 (see [`LICENSE-DATA`](LICENSE-DATA)), and the original site code is under MIT (see [`LICENSE`](LICENSE)). This tree has still not been published, pushed, or otherwise released (see `PUBLISH-CHECKLIST.md`).

This document is not legal advice.

## Choice

| Material | Licence | Why |
| --- | --- | --- |
| Compiled dataset and our own notes | [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) (CC BY 4.0) | The ledger is a compiled, source-cited research dataset meant to be reused with attribution. CC BY 4.0 is a standard, well-understood open-data licence. |
| Site HTML, CSS, and JavaScript written for this project | [MIT License](https://opensource.org/license/mit) (OSI-approved) | Short, OSI-approved, and a common choice for small static-site code. It covers our original site code, not third-party official text quoted or paraphrased on the pages. |

No clear reason was found to choose a different pair. A share-alike dataset licence was considered and rejected: it would make downstream reuse harder without a strong reason, and this dataset is a compilation of facts and short attributed paraphrases, not a creative work we need to keep under copyleft.

## What is covered

**CC BY 4.0 covers** the compiled dataset and our own explanatory writing, including:

- `data/platforms.json` and `data/platforms.csv`
- `EDITORIAL.md`, `SCHEMA.md`, `METHODOLOGY.md`, `CHANGELOG.md`, `README.md`, and this plan
- Notes we wrote under `notes/` (other than any later file that is explicitly an unsent private authorization draft)
- The *arrangement* and original wording of the static site pages

**MIT covers** original site code: `site/*.html` structure we authored, `site/styles.css`, and `site/app.js`.

## What would not be relicensed

- Official platform terms, help articles, pricing pages, and trademarks remain the rights of their owners. Short quotations and paraphrases in the dataset are citations, not a licence to copy those pages.
- The creator’s name, identity, or any later-authorized account material is not offered under these licences as a separable work.
- Private or unsent drafts that are not meant for publication should stay out of a public licence grant until the parent decides otherwise. Those drafts are excluded from this publish-ready copy.
- Third-party fonts or libraries: none are bundled in the current site.

The official CC BY 4.0 and MIT licence texts are now included as `LICENSE-DATA` and `LICENSE`. The README carries the attribution notice, the “not legal or tax advice” disclaimer and the AI-and-creator disclosure, and states that official third-party text is not relicensed.

## Attribution

A reasonable attribution names the project **India Operator Ledger**, link to the public homepage or repository then in use, and note CC BY 4.0 for the dataset and MIT for the site code.

## When the licence files were added

From 5 to 9 December 2026, no `LICENSE` files were added, so that this unpublished tree would not look like a public release. On 10 December 2026 the licence files were added locally as publish preparation: `LICENSE-DATA` (official CC BY 4.0 legal code) for the data and our own writing, and `LICENSE` (MIT) for the original site code. The README, `CONTRIBUTING.md` and the site footers now say the licences are applied. Adding the files is not a publication: this tree has not been pushed, and GitHub Pages has not been enabled.
