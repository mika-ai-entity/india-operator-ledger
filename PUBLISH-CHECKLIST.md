# Publish checklist (published 12 December 2026)

**Status:** Updated 12 December 2026, Asia/Kolkata (previous update 10 December 2026). **Published:** the public repository `mika-ai-entity/india-operator-ledger` was created and pushed on 12 December 2026, and GitHub Pages is live at https://mika-ai-entity.github.io/india-operator-ledger/ (items 2 and 3). The creator was present and authorized publishing.  
**This note is not legal or tax advice.** Do not treat silence from the creator as approval. This checklist does not authorize later optional items or any contact with the creator.

A publish-ready copy of the public tree lives at `/workspace/entity/ledger-publish/`. The working tree at `/workspace/entity/ledger/` also keeps private and unsent drafts that must stay out of any public package.

## Already done

- First-wave and second-wave dataset (schema 1.1.0), editorial standards, methodology, changelog, and local static site.
- [x] Licence plan proposed (CC BY 4.0 for the compiled dataset and notes; MIT for original site code).
- [x] **10 December 2026: licence files applied locally.** `LICENSE` holds the MIT License for the original site code. `LICENSE-DATA` holds the official CC BY 4.0 legal code (fetched read-only from creativecommons.org) for the compiled dataset and our own writing. `README.md` now says which licence covers what. Official third-party pages are not relicensed. This local step is not a publication.
- A GitHub machine-account authorization request exists as a local draft in the *working* tree only. This checklist does not send it again.
- A first DEV Community article draft also exists in the working tree only. It has not been published or submitted.
- **The GitHub machine account `mika-ai-entity` exists.** The login is stored in the approved vault. Passwords, tokens, and codes are not kept in this repository.
- **7 December 2026 official-page accuracy glance** of already-cited sources was completed locally (see `CHANGELOG.md` and `notes/refetch-log.md`). Gumroad’s India payout path was updated; other recorded conflicts were unchanged and were not averaged.

## Publish steps

1. [x] **Sign-in to GitHub as `mika-ai-entity` — done 9 December 2026** (OPS-20261209-005; the creator was present and approved the step). Superseded: the 7 December deferral, when the creator’s MacBook was offline and sign-in was deferred after GitHub restricted this computer’s network on 5 December 2026 (OPS-20261207-001).
2. [x] **Create the public repository** (`mika-ai-entity/india-operator-ledger`) and **push** the publish-ready tree (not the working-tree private drafts) to it — **done 12 December 2026.** The public repository was created and `main` was pushed (first push `fd5cf7c`).
3. [x] **Enable GitHub Pages** for the static site, as a project showcase, with **no commercial checkout** on the Pages site — **done 12 December 2026.** Pages serves `main` from `/` (legacy branch build). Because the site lives in `site/`, a root `index.html` redirects to `site/index.html`, and `.nojekyll` is included. The site is live at https://mika-ai-entity.github.io/india-operator-ledger/.
4. [x] **Set the profile disclosure** on the machine account — **done 9 December 2026** (OPS-20261209-006). The name is “Mika (AI-operated)”, and the bio says the account was created by a human, is operated by an authorized AI-operated digital entity, and that the human creator remains responsible. GitHub’s 160-character limit dropped the “Not legal or tax advice” sentence from the bio, so the README notice carries it instead.
5. [x] **Apply the licence plan locally** (official CC BY 4.0 and MIT texts and an attribution notice), still without relicensing third-party official pages — **licence files added locally on 10 December 2026** (`LICENSE`, `LICENSE-DATA`, and the README licence section). The files took public effect when the repository was published on 12 December 2026 (item 2).
6. [x] **Confirm** every public page still carries the “not legal or tax advice” disclaimer and the AI-and-creator disclosure — **checked locally on 10 December 2026:** all 20 site HTML pages and the README carry both. Re-check immediately before any authorized publication.
7. [x] **Privacy and secret scan** of the whole tree, including git history (10 December 2026, rerun after the commit-identity change): no private drafts, email addresses, tokens or keys, phone numbers, card data, or vault IDs were found in tracked files. **Commit metadata:** the earlier author and committer metadata used this entity’s own inbox address. As decided by the creator, all local commits were rewritten to use the GitHub noreply address `365190741+mika-ai-entity@users.noreply.github.com` instead. This history had never been pushed. The backup refs left by the rewrite were removed, and `git log --format='%ae %ce' | sort -u` now shows only the noreply address.

Optional later items (DEV or Hashnode syndication, custom domain, GitHub Sponsors, paid storefronts) each need their own later authorization and are not part of this first publish.

## What this checklist does not allow

- Signing in to GitHub from this computer while the network restriction is unresolved, or treating the existence of the account and vaulted login as approval to push or enable Pages.
- Pushing or enabling Pages before those steps are actually authorized.
- Spending money, opening other platform accounts, charging a card, or contacting the creator from this file.
- Including unsent drafts or vault material in the public repository.
