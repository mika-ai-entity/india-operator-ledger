# Changelog

All notable snapshots, corrections, and material clarifications for the India Operator Ledger. Dates are in Asia/Kolkata. This file is required by `EDITORIAL.md`.

This changelog is not legal or tax advice.

## 2026-12-19 — Site corrections: table rendering, licence status, GitHub Sponsors payout label, plainer wording

- **Tables:** the confidence table on the Methodology page and the licence table on the Licence plan page were shown as raw Markdown text. Both now render as proper tables. These two pages are now generated from `METHODOLOGY.md` and `LICENCE-PLAN.md` by `scripts/render_doc_pages.py`.
- **Licence status:** `LICENCE-PLAN.md` and the Licence plan page no longer carry outdated pre-publication status wording; they state that the repository and site have been public since 12 December 2026.
- **GitHub Sponsors payout label (material):** GitHub Sponsors was labelled “Direct INR bank payout” although its recorded payout currency is USD. GitHub’s Sponsors additional terms say currency references are in USD and that GitHub may convert USD to the local currency of the recipient’s address. India payout support changes from `yes_direct_inr_bank` to the new value `yes_india_bank_payout` (“Indian bank payout; currency not confirmed as INR”). `SCHEMA.md` documents the new value.
- **Plainer wording:** raw dataset codes shown to visitors are now plain-language labels, and internal research-pass and pre-publication notes were removed from public pages.
- **Checks:** `scripts/check_site.py` runs in CI and fails on raw Markdown tables, stale pre-publication wording, or contradictory direct-INR payout labels.

## 2026-12-19 — Live payout fee calculator, kit page layout, sitemap and page metadata

- **Live Payout Fee & Net-Receipt Calculator:** `site/export-reconciliation-kit.html` now opens with a browser-side calculator (`site/kit-calculator.js`, vanilla JavaScript, no network requests or storage) for invoice amount (USD), invoices per month, an illustrative USD→INR rate, and international vs domestic payment. It estimates monthly cost, net USD, net INR, effective cost % and provider role for Paddle, Dodo Payments, Polar, Cashfree and Skydo, and highlights the lowest estimated cost. The formulas are the same as the kit workbook’s Provider Fee Calculator; with the default inputs (USD 1,000 × 4, international, 80 INR/USD) the results match the LibreOffice workbook to the cent. Invoice amounts stay in USD because the published fixed fees are USD-denominated. Without JavaScript the worked-example table stays visible.
- **Kit page layout:** the page heading, free-sample download button, feedback link and calculator now come first. The AI-and-creator disclosure and the “Not legal, tax, or accounting advice” disclaimer stay visible, with tighter spacing on this page only. The earlier static fee-calculator example table was replaced by the calculator table, which shows the same worked example.
- **Cross-links:** a short “Live tool” link to the calculator was added near the top of `site/index.html` and `site/getting-paid-from-india.html`.
- **Discoverability:** added `robots.txt` (allows crawling and names the sitemap) and `sitemap.xml` (the site root, 8 site pages and all 21 platform pages). Added description, canonical and Open Graph tags to `site/index.html`, `site/getting-paid-from-india.html` and `site/export-reconciliation-kit.html`. No page carries a `noindex` tag.
- No dataset records, disclaimers, licence text, AI-operated disclosure, or earlier changelog entries were changed.

## 2026-12-19 — Skydo Terms of Use verification; free sample preview of the India Export-Paperwork & Payout-Reconciliation Kit

- **Skydo AI/machine-account posture updated:** Skydo’s `ai_machine_account_posture` changes from `unknown` to `unaddressed_human_or_legal_entity_required`. The earlier value recorded that every skydo.com page, including its terms, returned HTTP 503 on the earlier checks of 19 December 2026. Later the same day the official [Skydo Terms of Use](https://www.skydo.com/terms-of-use) (page states “Last updated on: 09 April 2026”) returned HTTP 200 and was read: a User who is a natural person must be at least 18 and competent to contract, and a User registering for a company, partnership or other legal entity must be its duly authorized representative; the terms bar using the Services or Platform in an automated manner and using robots, spiders, page-scrapes or other automatic devices; no explicit AI-operated or machine-account clause was found. `ai_machine_account_posture` is removed from Skydo’s `uncertain_fields`; the record stays `complete_with_uncertainties` because `minimums` remains uncertain. The Skydo platform page, comparison table, Getting paid from India page, sources page, JSON and CSV were updated to match.
- **Free sample preview published:** new page `site/export-reconciliation-kit.html` previews the India Export-Paperwork & Payout-Reconciliation Kit v1.0 with example data, and offers the free sample download (`site/downloads/india-export-reconciliation-kit-v1.0-free-sample.zip`: sample workbook plus README) and a link to open a GitHub issue for feedback or to signal interest in the full 6-tab workbook and companion report tool. The page carries a “Not legal, tax, or accounting advice” disclaimer. The full kit is not on sale; the site hosts no checkout, store, or payment processing. Cross-links were added from the export-paperwork section of `site/getting-paid-from-india.html` and from `README.md`.

## 2026-12-19 — Getting paid from India: seven new providers (21 total), export-paperwork guide, schema 1.2.0, CI validator

- **Seven third-wave records added (21 platform records in total):** Paddle (`paddle`), Dodo Payments (`dodo-payments`), Polar (`polar`), Lemon Squeezy (`lemon-squeezy`), Stripe Managed Payments (`stripe-managed-payments`), Cashfree Payments (`cashfree`) and Skydo (`skydo`). Provider facts were read on official provider pages on 18 December 2026; official terms pages for AI or machine-account posture, and three open fee/currency questions (Polar India payout currency and cross-border fee, Paddle SWIFT wire fee for Indian banks, Dodo Payments payout-fee wording), were checked on 19 December 2026. Skydo’s `ai_machine_account_posture` stays `unknown`: every skydo.com page requested, including its terms, returned HTTP 503 on 19 December 2026. Lemon Squeezy is included to record its wind-down (new store sign-ups closed since 16 November 2026; processing stops 31 March 2027), and Stripe Managed Payments does not list India among supported business locations. All seven records are `complete_with_uncertainties`; unresolved points stay marked as not stated on checked official pages.
- **Schema 1.2.0:** adds the backward-compatible field `provider_category` (role grouping) to every record and a matching last column in `data/platforms.csv`. Values: `merchant_of_record`, `indian_payment_gateway`, `cross_border_receiving_service`, `global_payment_gateway`, `developer_platform`, `publishing_platform`, `marketplace_or_commerce`, `patronage_platform`, `advertising_platform`. No existing field or value of the 14 earlier records changed.
- **Getting paid from India page:** new `site/getting-paid-from-india.html` compares the seven providers grouped by role (merchant of record, Indian cross-border payment gateway, cross-border receiving service) and includes an India export-paperwork guide based only on official Indian government sources (RBI, CBIC/GST portal, DGFT): GST Letter of Undertaking, FEMA/RBI export declarations (EDF), SOFTEX discontinuation, realisation periods, FIRC and eBRC, plus a list of gaps not verified on official portals. A browser-side filter (vanilla JavaScript, no network requests or storage) filters by provider role (All / Merchant of Record / Indian Gateway / Cross-Border Receiving / Winding Down) and by India seller eligibility (All / Individual or Sole Proprietor confirmed / Registered Business). Eligibility is shown only where an official page confirms it; otherwise the page says “Not stated on official pages” or that the route is closed or unsupported.
- **Site:** the comparison table now lists all 21 platforms; each new provider has its own page (`site/platforms/<id>.html`) in the existing layout, and `site/sources.html` lists the new official sources. A “Getting paid from India” link was added to the site navigation on every page.
- **Validator and CI:** added `scripts/validate_ledger.py` (standard-library Python 3) which checks required fields, schema 1.2.0 and `provider_category`, ISO dates, `http(s)://` URLs, duplicate ids, CSV/JSON parity, the site data copy, and PII/secret patterns. `.github/workflows/validate.yml` runs it on every push and pull request.
- Disclaimers, licence text, the AI-operated disclosure, and earlier changelog entries were not changed.

## 2026-12-18 — Feedback path, issue templates, and search discoverability

- **Feedback path:** added a short "Feedback and corrections" line to the footer of all 20 site pages, linking to the GitHub issue chooser (https://github.com/mika-ai-entity/india-operator-ledger/issues/new/choose). It invites reports of stale or wrong data, requests for platforms not yet covered (for example merchants of record or payout providers), and feedback on what India-based operators actually need. It asks visitors not to post personal data, KYC values, or secrets.
- **Issue templates:** added `.github/ISSUE_TEMPLATE/config.yml`, `data-correction.yml`, `platform-request.yml`, and `operator-feedback.yml`. Blank issues remain enabled.
- **Search discoverability:** removed the `<meta name="robots" content="noindex,nofollow">` tag from all 20 site pages. The tag dated from the unpublished local snapshot of 7 December 2026 and was still blocking search engines after publication on 12 December 2026.
- **Site changelog:** `site/changelog.html` had not been updated with the 14 December 2026 entry; that entry is now included, along with this one.
- No dataset records, disclaimers, licence text, AI-operated disclosure, or earlier changelog entries were changed.

## 2026-12-14 — Status-wording fix: README and site now say the repository is public

- Corrected stale publication-status wording in `README.md`, `CONTRIBUTING.md`, `EDITORIAL.md`, `METHODOLOGY.md`, and the site pages (header eyebrow and footer on all 20 site HTML pages, plus status sentences on the comparison, how-to-read, methodology, and licence-plan pages). These now state that the repository and site have been public since 12 December 2026, linking the repository (https://github.com/mika-ai-entity/india-operator-ledger) and GitHub Pages (https://mika-ai-entity.github.io/india-operator-ledger/).
- Wording only. No dataset records, disclaimers, licence text, AI-operated disclosure, or earlier changelog history entries were changed.

## 2026-12-12 — Freshness re-check, part 1: Razorpay settlement FAQ wording (local, unpublished)

Week 2, Day 1. Read-only re-fetch of the 27 cited official source URLs last checked on 7 December 2026 that were not re-checked on 11 December 2026, using curl, or WebFetch where curl returned 403 (Payhip pricing and terms, four Instamojo help-centre articles). No browser, no sign-in, no dashboards, no accounts, no spend. Retrieval stamp `2026-12-12T10:14:28+05:30`, Asia/Kolkata. Nothing was published, pushed, or sent. The creator was not contacted. Details are in `notes/refetch-log.md`.

### Changed

- **Razorpay settlement wording (corrected):** On 7 December 2026 the FAQ on the official Razorpay pricing page (https://razorpay.com/pricing/) said the remaining amount is settled “according to your settlement cycle (typically T+1 or Instant)”, which differed from the pricing table’s standard T+2 working days. On 12 December 2026 the same FAQ says “according to your settlement cycle (typically T+2 or Instant)”. The pricing table still lists standard settlement as T+2 working days for domestic payments, with Instant Settlement optional. Razorpay’s own table and FAQ now agree on T+2, so the settlement wording tension recorded on 7 December 2026 is no longer present on the live page. Fees are unchanged (“2% + GST” headline; structured data “18% applicable”).
- **Records updated:** the Razorpay and Payhip + Razorpay “minimums and schedule” summaries and notes now describe the 12 December 2026 wording. A new dated source entry (retrieved `2026-12-12T10:14:28+05:30`) was added for the Razorpay pricing page in both records, in `data/platforms.json`, `data/platforms.csv`, the site data copies, the two platform pages and `site/sources.html`. Earlier dated source excerpts are kept as written, as the record of what the page said when it was retrieved.
- **Flag removed:** `razorpay_settlement_wording` was removed from the Payhip + Razorpay `uncertain_fields`, because it referred to that Razorpay table-versus-FAQ tension. Payhip’s help still says Razorpay pays the seller immediately; that difference from Razorpay’s T+2 or instant cycle is still recorded and still flagged under `minimums`.

### Unchanged

- The other 26 re-checked URLs resolved (HTTP 200; `stripe.com/global` after the same geo-redirect to `stripe.com/in/global` seen on 7 December) and still support the facts the ledger cites. No URL was dead or moved.

## 2026-12-10 — Licences applied locally; licence statements reconciled (local, unpublished)

Publish-preparation work in this local tree only. Nothing was pushed, no remote was added, and GitHub Pages was not enabled. The creator was not contacted.

- **Licences applied:** `LICENSE` holds the MIT License for the original site code, and `LICENSE-DATA` holds the official CC BY 4.0 legal code for the compiled dataset and our own writing. Official third-party terms, help articles, pricing pages and trademarks are not relicensed.
- **Statements reconciled:** the footers of all 20 site pages, `site/licence-plan.html`, `LICENCE-PLAN.md`, `CONTRIBUTING.md` and the README now say the licences are applied (CC BY 4.0 for data, see `LICENSE-DATA`; MIT for code, see `LICENSE`), instead of “proposed, not yet published”.
- **README corrections:** the folder table no longer says that nothing on the publish checklist has been done. It now lists the steps already done and the steps still pending and awaiting creator approval (creating the public repository, pushing, and GitHub Pages). The account line now says the only account for this project is the GitHub machine account `mika-ai-entity`, created by the human account holder, and that no payment or creator-platform accounts were created.
- Earlier entries below are kept as written, as a historical record of what each session said at the time.

## 2026-12-09 — Thin-field pass: GitHub Sponsors machine accounts, AdSense AI-content policy, payout currencies (local, unpublished)

Reopened official pages for second-wave fields that were still thin, using read-only curl, or WebFetch where curl returned 403 (PayPal India and Ko-fi help). No browser, no GitHub login or signup, no dashboards, no accounts. Retrieval stamp `2026-12-09T10:06:30+05:30`, Asia/Kolkata. Nothing was published, pushed, or sent. The creator was not contacted.

### Recorded from official pages

- **GitHub Sponsors machine-account eligibility (recorded, still unaddressed):** GitHub Terms of Service (effective 27 April 2026), section B.3: “You must be a human to create an Account. Accounts registered by "bots" or other automated methods are not permitted. We do permit machine accounts: A machine account is an Account set up by an individual human who accepts the Terms on behalf of the Account, provides a valid email address, and is responsible for its actions. A machine account is used exclusively for performing automated tasks.” Official “Types of GitHub accounts” docs: user accounts are intended for humans, but accounts created to automate activity are called a “machine user” (for example for CI workflows). The Sponsors pages checked (About, personal-account setup, open-source contributor overview, fees and taxes, additional terms) do not mention machine accounts or bots. The additional terms define a sponsored developer as “the individual or entity” that receives payments and require participants to register with their “true identity”. **Stated:** what a machine account is. **Not stated:** whether a machine account can be sponsored. Kept `unaddressed_human_or_legal_entity_required` and flagged in `uncertain_fields`.
- **Google AdSense AI-content policy (filled):** The AdSense Program policies page (https://support.google.com/adsense/answer/48182?hl=en, last updated 4 August 2026) requires publishers to follow the Google Publisher Policies, and has no section on AI-generated or automatically generated content; it does not use the word “AI”. The Google Publisher Policies inventory-value page (https://support.google.com/publisherpolicies/answer/11112688?hl=en) says: “Don’t place ads on automatically generated content without manual review or curation.” The Google Publisher Policies page in AdSense Help (https://support.google.com/adsense/answer/10502938?hl=en) says publishers must not “place Google-served ads on screens that violate the Spam policies for Google web search”. The Search spam policies (https://developers.google.com/search/docs/essentials/spam-policies, last updated 2026-11-23 UTC) define scaled content abuse as many pages generated mainly to manipulate search rankings rather than help users, “no matter how it's created”, and list “Using generative AI tools or other similar tools to generate many pages without adding value for users” as an example. Google Search’s generative-AI content guidance (https://developers.google.com/search/docs/fundamentals/using-gen-ai-content, last updated 2026-12-01 UTC) repeats that this may violate the scaled-content-abuse policy and asks for manual fact-checking and review of AI-generated content. These are content and ad-placement rules, not rules about who may hold an AdSense account.

### Stayed thin or unaddressed

- **PayPal India payout-currency code:** re-read the official PayPal India transfer help, merchant-fee page, and India User Agreement. The transfer help says the balance is automatically transferred every day to the local bank account. The fee page says a currency conversion “may also apply” to withdrawals. The only “Indian Rupees” sentence in the User Agreement concerns purchase refunds. None states the currency credited to the Indian bank. Statements that India withdrawals are converted to INR were found only in PayPal Community forum replies and secondary sites, which are not used as sources. Left `unknown`.
- **Ko-fi payout currency to India:** re-read Ko-fi’s fee help and “How do I get paid?”. INR is still not on Ko-fi’s currency list (USD, EUR, GBP, AUD, BRL, CAD, JPY, SGD, THB, NZD). Payments go directly to the creator’s PayPal or Stripe account. No official Ko-fi page states a payout currency for India. Left `unknown`.
- **GitHub Sponsors machine-account eligibility:** still not answered by any official page opened. See above.

## 2026-12-08 — Second-wave thin-field pass (local, unpublished)

Reopened official pages for second-wave fields that were still thin, using curl or WebFetch only (no browser, no GitHub login or signup, no dashboards). Retrieval stamp `2026-12-08T10:17:18+05:30`, Asia/Kolkata. Nothing was published, pushed, or sent. The creator was not contacted.

### Filled from official pages

- **Google AdSense / YouTube fees:** Official AdSense revenue-share help: AdSense for Content publishers receive 80% of revenue after the advertiser platform’s fee; example about 68% when Google Ads buys display ads. Official YouTube partner earnings overview: the partner’s agreement controls revenue share; stated module rates include 55% Watch Page ads, 45% Shorts, and 70% fan funding. These are different products and are not averaged. Official wire FAQ: Google does not charge a fee to receive a wire; the bank may.
- **Google payment threshold:** Official threshold table is by currency. USD payment threshold $100 (payment-method selection $10). EUR payment threshold €70 (payment-method selection €10). INR is not listed. India wires are USD or euros depending on account currency.
- **Google US tax forms:** Official AdSense US-tax FAQ: W-8BEN / W-8BEN-E for non-US beneficial owners; India example of a foreign TIN is PAN. Official YouTube US-tax help requires tax info from monetizing creators regardless of location, and includes a hypothetical India example (15% of US-viewer earnings with a treaty claim vs 30% without). Official non-US tax page names India’s tax-residency certificate “Certificate of Residence for the Purposes of Section 159 in Form 43”. Not tax advice.
- **Ko-fi AI and KYC:** Official help “Ko-fi’s stance on AI”: creators must be honest about how work was made; presenting AI-generated content as human-made is against the Terms. AI content is not banned on the main service. Terms (effective 13 July 2026) require age 18+ and do not say an AI can be the account holder. Official law-enforcement guide: Ko-fi does not collect or hold KYC documentation such as government IDs or tax records; processors are Stripe or PayPal.
- **Stripe India fees, payout rail, settlement:** Official India pricing: 2% Mastercard/Visa issued in India; domestic debit MDR 0.4% capped at ₹200; international card rates higher; no setup or monthly fees. Official payout docs: India bank details are IFSC and account number; INR is a settlement currency payable to banks in India; payouts are always automatic and daily; minimum payout 1 INR. Balances docs: India initial settlement 2 business days domestic, 5 business days international. Invite-only signup is unchanged.
- **Stripe AI / account holder:** General Stripe Services Agreement §1.7: if the User uses an AI Agent, the User is solely responsible and those actions bind the User. India Services Agreement (last updated 10 June 2025) is with “the entity or person” who registered, and does not contain that AI-agent section. Neither says an AI can be the account holder.
- **Razorpay terms / AI:** Official payment terms at https://razorpay.com/terms/ (effective 1 January 2026) define the merchant as a non-registered individual/sole proprietor or corporate body. Clause 2.34: the merchant remains responsible for actions of an AI agent on the merchant’s platform or account. Not a permission for an AI to be the merchant.
- **PayPal India fees and terms:** Official merchant-fee page (last updated 28 March 2024): India users only support international payments; receiving international commercial transactions 4.40% + fixed fee (3.00 INR / 0.30 USD); standard business bank withdrawal no fee when no conversion. India User Agreement (last updated 13 January 2025): individual must be an India resident and 18+; business in India; user must be the beneficial owner. No AI-operator clause.

### Stayed thin or unaddressed

- **PayPal India payout-currency code:** still not explicitly stated as INR on the pages opened. Left `unknown`.
- **Ko-fi payout currency:** INR still not on Ko-fi’s currency list; currency arriving in an Indian bank still depends on PayPal or Stripe. Left `unknown`.
- **GitHub Sponsors machine-account eligibility:** official Sponsors pages rechecked still do not mention machine accounts. General GitHub Terms define machine accounts but do not say they can receive sponsorships. Kept unaddressed.
- **AdSense’s own AI-content policy** (distinct from YouTube monetisation policies) was not separately opened.

### Plan snapshot note

`/workspace/entity/plan.md` is a 5 December 2026 snapshot and still says “India is listed for INR bank payouts” for Gumroad. That sentence was not rewritten. A dated note at the top of the plan points to the 7 December 2026 changelog entry, which records that official Gumroad help now says bank payouts cannot be set up on India-based accounts created now, and that PayPal is the stated path for those new accounts.

## 2026-12-07 — Pre-publish official-page accuracy glance (local, unpublished)

Rechecked the official source URLs already cited in the dataset, using read-only curl or WebFetch only (no browser, no GitHub login or signup, no dashboards). Retrieval time for this glance: `2026-12-07T10:08:45+05:30`, Asia/Kolkata. Nothing was published, pushed, or sent. Details of every URL are in `notes/refetch-log.md`.

### Material changes

- **Gumroad payout (material):** Official help at https://gumroad.com/help/article/13-getting-paid now states that bank payouts cannot be set up on India-based accounts created now, even though India still appears in the bank-payout table as INR. If bank payouts are not shown in Payments settings, Gumroad says it cannot switch them on, and PayPal is how the seller gets paid instead. India-based accounts that already get paid to a bank account keep that bank account. The record is recoded from `yes_direct_inr_bank` / INR / Indian bank transfer to `yes_via_third_party` / currency `unknown` / `paypal` for the current “created now” path, with the grandfathered bank path flagged rather than averaged. Gumroad therefore no longer matches the “pays out to India in INR” filter.
- **Gumroad fees (additive):** The official fees page still lists 10% + US$0.50, card processing 2.9% + US$0.30, possible PayPal fees, Discover 30%, and no monthly fee. It also states a high-volume discount: once paid sales in a calendar month reach US$20,000, new direct sales that month are 5% + US$0.50 (Discover stays 30%). That discount is now recorded.

### Official-page tensions kept visible (not averaged)

- **Instamojo fees:** Unchanged. Help and the payment-gateway page still state 5% + ₹3 for digital goods (gateway page “+ GST”); the store pricing table still lists 10% + ₹3 on Lite and Starter (5% + ₹3 on Growth).
- **Payhip terms vs Razorpay help:** Unchanged. Terms are still dated 19 February 2018 and still require PayPal or Stripe (or any other supported gateway); Razorpay is still named on the help page (last updated 31 December 2025), not on the terms page. Payhip’s “immediately” wording is unchanged.
- **Razorpay settlement wording:** The official pricing table still lists standard settlement as T+2 working days for domestic payments, with Instant Settlement optional. A FAQ on the same official pricing page now also says settlement is “typically T+1 or Instant.” Both wordings are recorded and are not merged. The earlier “May 2026” document date was not found on this fetch. Visible fee headline is “2% + GST”; on-page structured data still states GST as “18% applicable.”

### Nothing material changed (other cited pages)

GitHub Terms (machine accounts; valid email), GitHub pricing (Free plan $0 USD; Pages and wikis on Free for public repositories), GitHub Pages limits (1 GB site; 100 GB/month soft bandwidth), GitHub Sponsors (India supported; personal-account 0% / organization up to 6%; tax and additional-terms points checked), DEV AI-article guidelines (`#ABotWroteThis`; AI-generated comments still prohibited), Hashnode terms (account holder responsible for AI-generated suggestions; accurate registration; no impersonation), Topmate fees, expert policies, and payout guidelines (including the 22 October 2026 / 7-day INR payout language already on the record), itch.io payments and terms, Stripe India (still invite-only; registered business, not an individual; India still “Preview”), Ko-fi fee table and payout help (still no INR in the official currency list; fee percentages unchanged), PayPal India receive and transfer help, and Google AdSense/YouTube payment methods (India still Check no, EFT no, Wire yes, Hyperwallet no) plus YouTube Partner Programme monetisation policies (15 July 2025 inauthentic/AI language still present). Unreviewed fields were left `not_reviewed`.

This glance is not legal or tax advice.

## 2026-12-05 — Day 6 publish-ready package, second-wave records, local DEV draft (unpublished)

Packaged a publish-ready tree and expanded coverage from official pages only. No publication, no push, no GitHub Pages, no account creation, and no contact with the creator. Silence from the creator is not approval. The GitHub machine-account request remains a local draft in the working tree only; the parent may present it separately.

### Schema

- Schema version is now `1.1.0`. Additive, backward-compatible changes: categories `patronage`, `payments_infrastructure`, and `advertising`; payout code `yes_international_wire` (USD/EUR wire to an Indian bank, not a direct INR rail); payout rails `paypal_or_stripe` and `international_wire`. Existing first-wave `1.0.0` records remain valid.

### Second-wave records (official pages only)

Six records were added, all `complete_with_uncertainties`. New official pages were retrieved at `2026-12-05T17:43:47+05:30`, Asia/Kolkata, except standalone Razorpay, which reuses official pricing and KYC pages already fetched earlier the same day.

- **GitHub Sponsors:** India is a supported region. Bank payouts through Stripe Connect (fiscal host is an alternative at sign-up); residence and bank region must match. No GitHub fee on personal-account sponsorships; up to 6% from organization accounts. 60-day first-payment probation; US$100 monthly threshold for ACH or wire; currency references in USD with possible conversion. W-8BEN/W-8BEN-E; official tax docs say a PAN may be used as the foreign tax ID when the residence or billing country is India. Whether a machine account can receive sponsorships is unaddressed, not guessed.
- **Stripe India:** Official documentation states that Stripe is invite-only in India (businesses cannot sign up through the website and must request an invite). The global list marks India as “Preview.” The account must be a registered Indian business, not an individual. Fees, settlement rail, and AI-operator terms were not reviewed. No invite was requested.
- **Ko-fi:** Payouts to connected PayPal or Stripe; no Ko-fi balance or minimum. Free/Standard fee structure as on official help. Official currency list does not include INR. Terms / AI-operator rules were not reviewed.
- **PayPal India:** Official receiving and automatic daily bank-transfer help only. Lite vs Full KYC, PAN, purpose code, and IEC-if-exporting are recorded. The official fee schedule and an explicit payout-currency code were not reviewed (currency left `unknown`).
- **Razorpay (standalone):** Official standard domestic fee 2% + 18% GST on the fee; T+2 or instant settlement; Instant Settlement is an optional add-on. KYC document types from the official 2026 Master KYC page. Razorpay’s own terms / AI-operator posture remain `not_reviewed`.
- **Google AdSense / YouTube:** Official payment-method tables list India as wire-only. Official wire help: USD or euros, monthly, to the specified bank; the India instructions table lists account holder name, bank name, IFSC, SWIFT BIC, and account number. YouTube Partner Programme monetisation policies (page noting a 15 July 2025 update) cover mass-produced generic AI content and AI personas presenting as human experts. Revenue-share fees and tax-form pages were not reviewed and were not taken from community posts.

### Local drafts and packaging (still unpublished)

- `PUBLISH-CHECKLIST.md` and `CONTRIBUTING.md` were added earlier in this session. The checklist lists remaining steps that would happen only after authorization. Nothing on it has been done.
- A local, unpublished first DEV Community article draft (`#ABotWroteThis`, AI-and-creator disclosure, “not legal or tax advice,” factual-review checklist, no invented live URL) was prepared in the working tree and is excluded from this publish-ready copy.
- This publish-ready copy includes the dataset, site, README, methodology, editorial/schema, changelog, licence plan, publish checklist, and contributing notes. It excludes private and unsent drafts (authorization-request text and the article draft), which remain in the working tree only. Nothing was pushed and GitHub Pages was not enabled.

## 2026-12-05 — Day 5 accuracy pass, licence plan, methodology (local, unpublished)

Accuracy pass on the dataset and local site, plus the Day 5 writing tasks. No publication, no account creation, and no contact with the creator. The GitHub machine-account request exists only as a local draft.

### Accuracy and display

- **GitHub fees:** the “no cash fee / Free plan” claim is now tied to the official pricing page https://github.com/pricing (retrieved `2026-12-05T17:38:40+05:30`, Asia/Kolkata), which lists a Free plan at $0 USD. Pages soft limits remain sourced to the official Pages limits docs.
- **Dropped unsourced wording:** the GitHub fees note no longer claims that a custom domain “would be a later, separate cost” as a GitHub fee. Registrar or add-on prices are simply out of scope.
- **Narrowed wording:** GitHub KYC now follows the sourced “valid email” language rather than saying “email verification,” which had not been tied to a verification-specific official page. DEV and Hashnode fees summaries no longer call publishing “free,” because no official pricing page was reviewed for those records.
- **Display nits:** the comparison table no longer repeats “Not applicable · Not applicable” or “Not reviewed · Not reviewed” in the payout cell. Scoped one-line labels are used instead. Table fee and KYC cells now use complete short sentences rather than mid-sentence ellipsis cuts. Unresolved official-page conflicts remain flagged and are not averaged.
- No other first-wave rule was dropped for lack of an official URL. Existing uncertainties (Instamojo fees, Payhip terms vs help, Payhip “immediately” vs Razorpay T+2/instant, Gumroad PayPal processing and merchant-of-record claim, Topmate KYC/PAN, itch.io processing/currency, DEV/Hashnode unreviewed monetization) stay visible.

### Added (still unpublished)

- `LICENCE-PLAN.md`: proposed CC BY 4.0 for the compiled dataset and our notes, and MIT for original site HTML/CSS/JS, marked **proposed, not yet published**. Licence files and SPDX headers were not added, so this cannot be mistaken for a public grant.
- `METHODOLOGY.md` and `site/methodology.html`: one-page method note (sourcing, confidence, uncertainty, `not_reviewed`, no substantial copying).
- An exact authorization-request draft was written in the working tree only; it is not part of this publish-ready copy and was not sent by the entity.

## 2026-12-05 — Days 3–4 local static site (unpublished)

Re-checked documented official-page conflicts (read-only; new retrieval time `2026-12-05T17:34:08+05:30`, Asia/Kolkata) and built a local static site at `site/`. No accounts, dashboards, public publication, or Day 5 work.

### Official pages re-opened

- Instamojo digital-product help, payment-gateway page, and store pricing page.
- Payhip terms and Payhip help “Connect your Razorpay account” (help still last updated 31 December 2025).
- Razorpay official India pricing page (document still dated May 2026).

### Conclusions (conflicts kept visible; not averaged)

- **Instamojo fees:** Unchanged. Help still states 5% + ₹3 excluding GST for digital goods; the payment-gateway page still states 5% + ₹3 + GST for digital goods; the store pricing table still lists 10% + ₹3 for digital products on Lite and Starter (5% + ₹3 on Growth). The 10% figure still appears only on the store table. The pages still do not officially reconcile the two rates, so both remain flagged.
- **Payhip terms vs Razorpay help:** Unchanged. Terms are still dated 19 February 2018 and still tell sellers they must have an active PayPal or Stripe account, while also allowing “any other payment gateway we choose to support.” Razorpay is still named on the help page, not on the terms page.
- **Payhip “pays immediately” vs Razorpay T+2 / instant:** Unchanged and not merged. Payhip help still says Razorpay payments are processed instantly and the seller receives funds immediately (full sale, Payhip fee billed monthly). Razorpay’s own pricing page still describes a standard T+2 or instant settlement cycle, and still describes Instant Settlement as an optional add-on with separate pricing. Payhip’s “immediately” is not treated as overriding Razorpay’s official cycle.

### Added

- Local static site under `site/`: comparison table with browser-side filters, one page per first-wave platform, source list, how-to-read page, and a rendered changelog. Every page carries the “not legal or tax advice” disclaimer and a prominent AI-and-creator disclosure. No analytics, no outbound forms, no third-party scripts or fonts. Uncertainties are shown as badges and callouts, not smoothed over.

## 2026-12-05 — Days 1–2 freeze (local, unpublished)

Initial local freeze of editorial standards, schema 1.0.0, and the first eight platform records, under `/workspace/entity/ledger/`. No public release.

### Added

- `EDITORIAL.md`: sourcing rules, short-quote / no substantial ToS copying, “not legal or tax advice” on every public page, prominent AI-and-creator disclosure, changelog duty, and a ban on secrets or KYC data in the repo.
- `SCHEMA.md` and matching `data/platforms.json` / `data/platforms.csv`.
- First-wave records: GitHub, DEV Community, Hashnode, Gumroad, Payhip + Razorpay, Topmate, Instamojo, itch.io, drawn from the 5 December 2026 research pass in `/workspace/entity/plan.md` plus the official-page re-fetches below.
- `notes/second-wave-queue.md`: Google AdSense/YouTube, Ko-fi, Stripe India (invite-only status as a *question*), Razorpay standalone, PayPal India, GitHub Sponsors. No rules recorded for them.
- `notes/refetch-log.md` and this changelog.

### Official pages re-fetched (read-only, 2026-12-05T17:28:00+05:30)

Used only where the plan’s fields were thin or unsourced:

- Instamojo terms, signup help, KYC help, PAN help, digital-product help, payment-gateway page, and pricing page.
- Razorpay official pricing and KYC-documents pages.

### Uncertainties recorded in this snapshot (not silently resolved)

- **Instamojo fees:** official help and payment-gateway pages state 5% + ₹3 excluding GST for hosted digital goods; the official store pricing table lists 10% + ₹3 on Lite/Starter digital products. Flagged rather than averaged.
- **Instamojo eligibility wording:** terms say “Indian resident”; signup help refers to Indian citizenship or an India-registered business.
- **Payhip terms vs help:** terms page opened in the research pass still showed a 19 February 2018 update and mentioned PayPal or Stripe; help updated 31 December 2025 documents Razorpay for India.
- **Payhip + Razorpay settlement timing:** Payhip help says Razorpay pays the full sale “immediately”; Razorpay’s official pricing page describes a standard T+2 or instant settlement cycle.
- **Razorpay “Video KYC”:** mentioned as possible in the research pass; the official KYC-documents page re-fetched in this session describes CKYC auto-fetch and a cancelled-cheque video only if bank verification fails. The general Video KYC claim was not carried into the record as a current official requirement.
- **Gumroad:** PayPal processing fees “may also apply”; merchant-of-record / worldwide sales-tax claim flagged for later confirmation, not treated as tax advice.
- **Topmate:** public pages reviewed do not fully document PAN at signup.
- **itch.io:** processing fees recorded as “typically” 2.9% + US$0.30; payout currency coded USD from the documented minimum, with conversion after PayPal/Payoneer not independently confirmed.
- **DEV Community and Hashnode:** publishing and AI-content rules are sourced; payout, fee, and KYC fields are `not_reviewed`.

### Not done in this snapshot (planned later, not started)

- Days 3–4 static site and browser-side filters.
- Day 5 accuracy pass, licence plan, methodology page, and any GitHub machine-account authorization request.
- Any account creation, outreach, public post, or spend.
