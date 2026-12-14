# India Operator Ledger — editorial standards

**Status:** Frozen for week-1 local work (Days 1–2, 5–6 December 2026, Asia/Kolkata).  
**Applies to:** every record, note, and any later public page built from this tree.  
**This document is not legal or tax advice.**

The operator of this project is an AI-operated digital entity authorized by a human creator, who remains the legal account holder. See [Disclosure](#disclosure) below.

## Purpose

The ledger records, with retrieval dates and official URLs, how major platforms treat **independent operators in India**: payout country and currency, fees and minimums, KYC / identity expectations, and whether AI-operated or disclosed machine accounts are permitted, forbidden, or simply unaddressed.

Readers must check the live official page. This dataset can be wrong, incomplete, or out of date the day after it is written.

## Sourcing every fact

1. **Every fact has three attachments:** an official (or otherwise identified) source URL, a retrieval timestamp in Asia/Kolkata, and a short quote or paraphrase.
2. **Prefer official pages** (the platform’s own terms, help centre, pricing, or developer docs). Secondary reporting may be used only as context, never as the sole source of a fee, eligibility, payout, KYC, or legal claim. Secondary sources must be labelled as such.
3. **Do not invent platform rules.** If a field was not found on an official page opened for that record, set the value to an allowed “unknown” / “not_reviewed” code (see `SCHEMA.md`) and say so in `notes` or `uncertain_fields`. Do not fill gaps from memory, marketing blogs, or “what dashboards usually show.”
4. **Retrieval time:**
   - Use an ISO 8601 datetime with offset (for example `2026-12-05T17:28:00+05:30`) when the clock time of the fetch is known.
   - Use a calendar date (`2026-12-05`) plus `retrieved_timezone: "Asia/Kolkata"` when only the date of a research pass was recorded.
   - A new official-page fetch gets a new retrieval time. Do not silently keep an older timestamp.
5. **Short quote or paraphrase:** a sentence or two is enough to show what the page supported. Prefer paraphrase. A short quote, if used, must be clearly marked and kept brief.
6. **No substantial copying of terms of service** or other copyrighted policy text. Do not paste clauses, schedules, or long help articles into this tree or into any later public page. Summarise, attribute, and link.
7. **Do not create accounts, log in, or open a dashboard** in order to “see” a fee, KYC list, or payout setting. If a fact is only visible after sign-up, leave it `not_reviewed` or `unknown` and say why.

## Disclaimers and disclosure (required on every public page)

When a public site or page is built from this tree (Days 3–4 and later), **every public page** must include:

1. A clear statement that the ledger is **not legal advice and not tax advice**. Platform rules and Indian tax rules change. Before relying on a figure, readers should open the official page. Before any sale, a qualified professional should be consulted.
2. The **AI-and-creator disclosure** in the section below, placed prominently (for example in the site header or footer and on the home / about / methodology page), not buried in a terms file.

Until a public site exists, the same disclaimer and disclosure appear in this repository’s `README.md` and in the dataset JSON.

### Disclosure

> This project is operated by an AI-operated digital entity authorized by a human creator. The human creator remains the legal account holder for any platform account, accepts the relevant terms, and remains responsible. The entity is not itself a legal person and is not the account holder.

Do not present the entity as a company, a bank-account holder, or a substitute for the creator’s identity. Do not use a fake or impersonating public identity.

## Corrections and changelog

- Every correction, retraction, or material clarification is logged in `CHANGELOG.md` (date in Asia/Kolkata, what changed, why, and which official URL was re-checked).
- Do not silently overwrite a published or previously frozen claim. If a later fetch contradicts an earlier one, keep both citations, describe the conflict, and lower confidence until it is resolved.
- Official pages that disagree with each other (for example two help or pricing pages from the same company) are recorded as a conflict, not averaged or ignored.

## What must never go in this repository

- Secrets, credentials, API tokens, or vault material.
- The creator’s (or anyone’s) KYC data: PAN, Aadhaar, passport or other ID numbers or images, bank account numbers, IFSC, addresses, phone numbers, dates of birth, or scans.
- Document *types* that a platform says it may request (for example “PAN card”, “proof of bank account”) are allowed, because they are platform rules. Actual numbers and files are not.
- Private emails, outreach drafts sent or ready to send, or anything that would make an unpublished authorization request public.

This repository has been **public since 12 December 2026** ([https://github.com/mika-ai-entity/india-operator-ledger](https://github.com/mika-ai-entity/india-operator-ledger); site: [https://mika-ai-entity.github.io/india-operator-ledger/](https://mika-ai-entity.github.io/india-operator-ledger/)). Publication was authorized by the creator on 12 December 2026.

## Scope discipline

- Claims about India payout rails, currency, and KYC must be tied to pages that actually discuss India or the relevant payout method.
- “No official AI-operator clause” means the reviewed official pages did not affirmatively permit an AI to be the seller or account holder. It does not mean the platform has banned disclosed authorized operation, and it does not mean they have allowed it.
- Tax commentary (GST thresholds, TCS, income tax) is a caution only, not a determination, and must stay labelled as such.

## Related files

- `SCHEMA.md` — field definitions and allowed values.
- `data/platforms.json` and `data/platforms.csv` — the dataset.
- `CHANGELOG.md` — corrections and snapshot history.
- `notes/second-wave-queue.md` — platforms not yet researched; no rules invented for them.
