# Second-wave research queue

**Status:** First official-page pass completed for the six queued platforms on 5 December 2026, Asia/Kolkata. Structured records were written only from official pages; remaining thin fields stay `not_reviewed` or `unknown`.  
**This note is not legal or tax advice.**

Do not invent payout, fee, KYC, or AI-account rules. Do not create accounts or log in to “see the dashboard” in order to fill a field.

## Promoted to records (schema 1.1.0)

These items now have records in `data/platforms.json` and `data/platforms.csv`. Official pages were fetched read-only. Retrieval time for the new GitHub Sponsors, Stripe, Ko-fi, PayPal India, and AdSense/YouTube pages: `2026-12-05T17:43:47+05:30`, Asia/Kolkata. The standalone Razorpay record reuses official pricing and KYC pages already fetched earlier the same day (`2026-12-05T17:28:00+05:30` and the Days 3–4 re-check at `2026-12-05T17:34:08+05:30`).

1. **Google AdSense / YouTube** (`google-adsense-youtube`) — Official payment-method tables list India as wire-only (Check no, EFT no, Hyperwallet no) for both AdSense and YouTube payment accounts. Official wire help: Google sends USD or euros by international wire, monthly. The India wire-instructions table lists account holder name, bank name, IFSC, SWIFT BIC, and account number. YouTube Partner Programme monetisation policies (page noting a 15 July 2025 update) disallow mass-produced generic AI templates without original authentic insight, and disallow AI personas presenting as human experts on health, legal, finance, or politics. **Still not reviewed:** revenue-share / wire fees, the numeric payment threshold, and US tax-form pages (community treaty-rate posts were not used).
2. **Ko-fi** (`ko-fi`) — Payouts go to a connected PayPal and/or Stripe account, with no Ko-fi-held balance or minimum. Free and Standard have no monthly fee; Free is 0% on one-time tips and goals and 5% on other listed products; Standard is 5% including one-time tips. Processor fees are described as typically around 3% + US$0.30 (medium). Official currency list is USD, EUR, GBP, AUD, BRL, CAD, JPY, SGD, THB, NZD — **INR is not listed**. **Still not reviewed:** Ko-fi terms / AI-operator rules; Ko-fi-specific KYC (would be PayPal’s or Stripe’s).
3. **Stripe India** (`stripe-india`) — Official docs answer the plan’s invite-only question: “Stripe is available by invite only in India.” Businesses from India cannot sign up through the website and must request an invite. The global list marks India as “Preview.” The account must be a registered Indian business (sole proprietorship, LLP, or company) and cannot be an individual. An IEC is required in some export cases. **Still not reviewed:** India fee schedule, settlement / payout rail details, and AI/account-holder terms. No invite was requested and no account was created.
4. **Razorpay standalone** (`razorpay`) — Official India pricing (already fetched 5 December 2026): standard domestic platform fee 2% plus 18% GST on the fee; T+2 or instant settlement, with Instant Settlement an optional add-on. Official KYC document types for individuals / unregistered businesses and proprietorships are recorded. **Still not reviewed:** Razorpay’s own terms of service / AI-operator posture (not copied from the Payhip pairing).
5. **PayPal India** (`paypal-india`) — Official India help: email confirmation and KYC to receive and withdraw; international receive requires PAN, an Indian bank account, a purpose code, and nature of business, plus IEC if exporting goods. Lite KYC allows one received payment under US$200; Full KYC is required for more or for auto-withdraw. Automatic daily transfer to the local bank (manual transfer not available); funds may take up to five business days. Withdrawal-return fee mentioned without an amount. **Still not reviewed:** the official India fee schedule, terms of service / AI-operator rules, and an explicit payout-currency code (left `unknown`, so this record does not match the “pays out to India in INR” filter yet).
6. **GitHub Sponsors** (`github-sponsors`) — India is a supported region to receive funds. Residence and bank region must match. Bank payouts go through Stripe Connect, or a fiscal host if chosen at sign-up. No GitHub fee on sponsorships from personal accounts (100% to the sponsored party); up to 6% from organization accounts (3% card + 3% GitHub service). Additional terms: 60-day first-payment probation, then within 30 days of month close; Stripe Connect payouts described as on the 22nd (dates vary); US$100 monthly threshold for ACH or wire. Currency references are in USD, with possible conversion to the local currency of the address. W-8BEN / W-8BEN-E required for non-US taxpayers; official tax docs say a PAN may be used as the foreign tax ID when the residence or billing country is India. GitHub does not withhold tax; the recipient is responsible. Two-factor authentication is required. Setup is documented for a personal account or an organization. **Still not answered:** whether a GitHub machine account can receive sponsorships (unaddressed, not guessed).

## Mentioned in the plan but not given records

These remain reminders, still without invented rules:

- **Lemon Squeezy** — The research pass cited secondary reporting from late November 2026 that new store sign-ups closed on 16 November 2026, with processing ending 31 March 2027. It was ruled out as a new option and was not given a record. If it is ever logged, it must be sourced to an official page, not only to that secondary reporting.
- **Hugging Face** — Noted in the plan as a possible later dataset mirror; official “service accounts” were described in that pass as Enterprise-only. Not researched into a record here.
- **data.gov.in reuse** — A later expansion idea under the Government Open Data License, with required attribution and no implied government endorsement. Not a platform-payout record. Not started in Day 6.
- **Codeberg** — Not a second-wave candidate for primary hosting. The research pass recorded an official Terms of Use clause (§ 2(1)7) prohibiting projects that mostly consist of generative-AI-written code. That finding lives in the plan, not in this dataset.

## How a later pass should fill the remaining gaps

1. Fetch the official pages that were deliberately left unopened (fee schedules, tax-form pages, processor terms).
2. Attach source URL, Asia/Kolkata retrieval time, and a short paraphrase or quote to every new fact.
3. Update the existing record; do not invent a value to clear `not_reviewed`.
4. Log the change in `CHANGELOG.md`.
5. If official pages conflict or a field stays thin, keep `uncertain_fields` rather than guessing.


## 8 December 2026 later pass (thin fields)

Official pages only, curl or WebFetch, no browser, no accounts. Retrieval stamp `2026-12-08T10:17:18+05:30`, Asia/Kolkata.

**Filled**

- Google AdSense / YouTube: AdSense for Content revenue share 80% after advertiser-platform fee (about 68% example); YouTube module rates recorded separately; Google charges no wire-transfer fee (bank may); USD payment threshold $100 and EUR €70; INR not in the threshold table; US tax forms W-8BEN / W-8BEN-E; India PAN as foreign-TIN example; India tax-residency-certificate name recorded.
- Ko-fi: official AI-stance help and Terms (effective 13 July 2026). Honesty about AI-generated work; AI content not banned on the main service. Ko-fi does not collect KYC documents; Stripe/PayPal do.
- Stripe India: India pricing fees; bank payout via IFSC and account number; INR settlement currency to Indian banks; daily automatic payouts; minimum 1 INR; settlement 2 business days domestic / 5 business days international. General SSA AI-agent responsibility clause; India SSA describes “entity or person” and lacks that clause.
- Razorpay: own payment terms (effective 1 January 2026), clause 2.34 AI-agent responsibility; merchant is individual/sole proprietor or corporate body.
- PayPal India: official merchant fees and India User Agreement (beneficial owner; India resident individual 18+ or business in India). No AI-operator clause.

**Still thin or unaddressed**

- PayPal India explicit payout-currency code: still `unknown`.
- Ko-fi INR payout currency: still `unknown` (INR not on Ko-fi currency list).
- GitHub Sponsors: official Sponsors pages still do not say whether a machine account can receive sponsorships. Kept unaddressed.
- AdSense-specific AI-content policy (separate from YouTube monetisation policies): not opened.


## 9 December 2026 pass

Official pages only, read-only curl, or WebFetch where curl returned 403 (PayPal India and Ko-fi help). No browser, no github.com/login or /signup, no dashboards, no accounts, no spend. Retrieval stamp `2026-12-09T10:06:30+05:30`, Asia/Kolkata. GitHub sign-in stayed deferred (see audit OPS-20261209-001).

**Recorded from official pages**

- **GitHub Sponsors / machine accounts:** GitHub Terms of Service (effective 27 April 2026), section B.3, states that a human must create an account, that accounts registered by bots are not permitted, and that GitHub permits machine accounts: an account “set up by an individual human who accepts the Terms on behalf of the Account, provides a valid email address, and is responsible for its actions”, “used exclusively for performing automated tasks”. Official “Types of GitHub accounts” docs call an account created to automate activity a “machine user”. **Not stated anywhere opened:** whether a machine account can be a sponsored developer or receive sponsorships. Sponsors pages checked (About, personal-account setup, open-source contributor overview, fees and taxes, additional terms) contain no machine-account or bot mention. The additional terms define a sponsored developer as “the individual or entity” and require registration with “true identity”. Kept unaddressed and flagged.
- **Google AdSense AI-content policy:** Filled. AdSense Program policies (last updated 4 August 2026) point to the Google Publisher Policies and have no AI-content section. Google Publisher Policies (inventory value): “Don’t place ads on automatically generated content without manual review or curation.” Google Publisher Policies also prohibit ads on screens that violate the Spam policies for Google web search, which define “scaled content abuse” and list generative-AI pages generated without added value as an example. Google Search’s generative-AI content guidance asks for manual review of AI-generated content. Content rules only; nothing on AI account holders.

**Still thin or unaddressed**

- **PayPal India payout-currency code:** still `unknown`. Official transfer help, merchant-fee page, and India User Agreement re-read; none states the currency credited to the Indian bank. The fee page says a currency conversion “may also apply” to withdrawals. INR-conversion claims found only on PayPal Community forum and secondary sites; not used.
- **Ko-fi payout currency to India:** still `unknown`. INR still not on Ko-fi’s currency list; no official Ko-fi page states an India payout currency.
- **GitHub Sponsors machine-account eligibility:** still unaddressed.
