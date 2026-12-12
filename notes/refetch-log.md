# Official-page re-fetches (Days 1–2 session)

**Session date:** 5 December 2026, Asia/Kolkata.  
**Retrieval timestamp used for these fetches:** 2026-12-05T17:28:00+05:30.  
**Method:** read-only WebSearch to locate official URLs, then WebFetch of the live page. No accounts, no logins, no dashboards, no spend.

Facts already researched in `/workspace/entity/plan.md` on 5 December 2026 were reused with that calendar date (the research pass did not record a per-page clock time). Only thin or unsourced fields were re-fetched.

## Why these pages

- Instamojo was listed in the plan without specific help-centre URLs, and its fee was described as “commonly cited” / “confirm on signup.” Signup confirmation is not allowed in this project, so official public pages were opened instead.
- Razorpay’s own fee in the Payhip record had been paraphrased as “from about 2%” via Payhip’s help page. The official Razorpay pricing page and the official KYC-documents page were opened so those fields would rest on Razorpay’s own text.

## Pages fetched

| URL | Used for |
| --- | --- |
| https://www.instamojo.com/company/terms/ | Eligibility (18+, Indian resident), merchant as legal person, no AI-seller clause |
| https://instamojo.zendesk.com/hc/en-us/articles/360015240632-Sign-Up-on-Instamojo | India service area wording, PAN and bank details at signup, payout to onboarding bank account |
| https://instamojo.zendesk.com/hc/en-us/articles/207751889-What-documents-are-required-to-submit-KYC | KYC document types; T+3 payout FAQ; help-centre fee list |
| https://instamojo.zendesk.com/hc/en-us/articles/209156005-I-don-t-have-a-PAN-Card | PAN mandatory to collect payments |
| https://instamojo.zendesk.com/hc/en-us/articles/208531995-How-to-create-a-digital-product-link | Digital-goods fee 5% + ₹3 excluding GST; self-hosted “Other” at 2% + ₹3 |
| https://www.instamojo.com/payment-gateway/ | Marketing statement of 2% + ₹3 + GST physical / 5% + ₹3 + GST digital; 3 business-day payouts |
| https://www.instamojo.com/pricing/ | Store-plan fee table (conflicts with help-centre digital-goods rate); T+3 FAQ; no multi-currency |
| https://razorpay.com/pricing/ | Standard domestic platform fee 2% + 18% GST on the fee; T+2 or instant settlement; page dated May 2026 |
| https://razorpay.com/docs/payments/business-types-kyc-documents | Individual/unregistered and proprietorship KYC document types under 2026 Master KYC guidelines |

## Material results of the re-fetch

- Instamojo fees are **not** a single settled official figure: help and payment-gateway pages say 5% + ₹3 excluding GST for hosted digital goods; the store pricing table lists 10% + ₹3 on Lite/Starter digital products. The conflict is flagged in the Instamojo record.
- Razorpay’s standard domestic fee is **2% plus 18% GST on the platform fee** on the official pricing page, which is more precise than Payhip’s “from about 2%” citation.
- The official Razorpay KYC-documents page describes CKYC auto-fetch and a cancelled-cheque video only if bank verification fails. It did not, on this fetch, state a general “Video KYC” step. The earlier plan mention of possible Video KYC was therefore not copied as a current official requirement.

## Days 3–4 re-check (2026-12-05T17:34:08+05:30, Asia/Kolkata)

Read-only WebFetch of official pages already flagged as conflicting. No accounts, no logins, no dashboards, no spend. Conflicts were not averaged.

| URL | Finding |
| --- | --- |
| https://instamojo.zendesk.com/hc/en-us/articles/208531995-How-to-create-a-digital-product-link | Unchanged: digital goods 5% + ₹3 excluding GST (self-hosted “Other” 2% + ₹3 excluding GST). |
| https://www.instamojo.com/payment-gateway/ | Unchanged: 2% + ₹3 + GST physical; 5% + ₹3 + GST digital. |
| https://www.instamojo.com/pricing/ | Unchanged: store table still lists digital-product fees of 10% + ₹3 (Lite, Starter) and 5% + ₹3 (Growth). Conflict with help/gateway pages stands. |
| https://payhip.com/terms | Unchanged: “Last updated: 19 February 2018.” Still requires an active PayPal or Stripe account; also allows “any other payment gateway we choose to support.” Razorpay is not named. |
| https://help.payhip.com/article/368-connect-your-razorpay-account | Unchanged: last updated 31 December 2025; documents Razorpay for India; says Razorpay payments are processed instantly and the seller receives funds immediately; Payhip fee billed monthly. |
| https://razorpay.com/pricing/ | Unchanged: document still dated May 2026; standard T+2 or instant settlement cycle; Instant Settlement described as an optional add-on with separate pricing. |

## Day 5 official-page fetch (2026-12-05T17:38:40+05:30, Asia/Kolkata)

Read-only WebFetch of https://github.com/pricing to source the GitHub Free-plan $0 USD figure, which had previously rested only on the Pages-limits page. The pricing page lists a Free plan at $0 USD and lists Pages and wikis on the Free plan for public repositories. Soft limits remain sourced to the Pages limits documentation. No account was created and no dashboard was opened.

## Day 6 official-page fetches (2026-12-05T17:43:47+05:30, Asia/Kolkata)

Read-only WebFetch and WebSearch of official pages for the six second-wave queue items. No accounts, no logins, no dashboards, no invites, no spend. Rules were recorded only where an official page supported them. Fees, tax forms, or terms that were not opened were left `not_reviewed`.

| URL | Used for |
| --- | --- |
| https://docs.github.com/en/sponsors/getting-started-with-github-sponsors/about-github-sponsors | India as a supported region to receive funds; 0% GitHub fee on personal-account sponsorships; up to 6% on organization-account sponsorships |
| https://docs.github.com/en/sponsors/receiving-sponsorships-through-github-sponsors/setting-up-github-sponsors-for-your-personal-account | Personal-account (or organization) setup; Stripe Connect or fiscal host; residence and bank region must match; 2FA required |
| https://docs.github.com/en/sponsors/receiving-sponsorships-through-github-sponsors/tax-information-for-github-sponsors | W-8BEN / W-8BEN-E for non-US taxpayers; PAN may be used as the foreign tax ID when residence or billing country is India; GitHub does not withhold tax |
| https://docs.github.com/en/site-policy/github-terms/github-sponsors-additional-terms | 60-day first-payment probation; later remittance within 30 days of month close; Stripe Connect around the 22nd; US$100 ACH/wire monthly threshold; USD references with possible conversion; sponsored developer described as an individual or entity; no machine-account language on the pages opened |
| https://docs.stripe.com/india-accept-international-payments | Invite-only in India; cannot sign up through the website; registered Indian business required, not an individual; IEC in some export cases |
| https://stripe.com/global | India listed as “Preview” |
| https://help.ko-fi.com/hc/en-us/articles/360002506494-Does-Ko-fi-take-a-fee | Free and Standard fee structure; US$0 / month; typical processor fee language; official currency list does not include INR |
| https://help.ko-fi.com/hc/en-us/articles/115003980093-How-do-I-get-paid | PayPal and/or Stripe; no Ko-fi balance or minimum; no Payoneer/Wise direct bank option |
| https://www.paypal.com/in/cshelp/article/how-do-i-receive-payments-through-paypal-help667 | Email and KYC; international receive: PAN, Indian bank, purpose code, nature of business, IEC if exporting goods; Lite vs Full KYC |
| https://www.paypal.com/in/cshelp/article/how-do-i-transfer-funds-to-my-bank-account-help394 | Automatic daily transfer to a local bank; manual transfer not available; up to five business days; withdrawal-return fee mentioned without an amount |
| https://support.google.com/adsense/answer/1714397?hl=en | India payment methods: Check no, EFT no, Wire yes, Hyperwallet no (AdSense and YouTube payment accounts) |
| https://support.google.com/adsense/answer/3372975?hl=en | Monthly international wire in USD or euros; India wire-instructions table includes account holder name, bank name, IFSC, SWIFT BIC, and account number |
| https://support.google.com/youtube/answer/1311392?hl=en-in | YouTube Partner Programme monetisation policies, including the 15 July 2025 inauthentic / mass-produced and AI-persona rules |

Razorpay official pricing and KYC-documents pages were not re-fetched in this batch; the standalone Razorpay record reuses the 5 December 2026 fetches already logged above.

## 7 December 2026 pre-publish accuracy glance (2026-12-07T10:08:45+05:30, Asia/Kolkata)

Read-only recheck of official source URLs already cited in the dataset. Tools: curl (followed redirects) first; WebFetch only where curl returned 403 or 429. No browser, no github.com/login or /signup, no dashboards, no accounts, no spend. Cited facts were compared to the live official pages. Material changes and unchanged conflicts are logged in CHANGELOG.md.

### Fetch method and HTTP result

| URL | Method | Result |
| --- | --- | --- |
| https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits | curl | 200; unchanged 1 GB site / 100 GB/month soft bandwidth |
| https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features | curl | 200; Pages still described as static hosting; no change to recorded GitHub Pages facts |
| https://docs.github.com/en/site-policy/github-terms/github-terms-of-service | curl | 200; machine-account and valid-email language unchanged |
| https://github.com/pricing | curl | 200; Free plan still $0 USD; Pages and wikis still listed on Free for public repositories |
| https://dev.to/guidelines-for-ai-assisted-articles-on-dev | curl | 200; `#ABotWroteThis` and ban on AI-generated comments unchanged |
| https://dev.to/terms | curl | 200; terms page still sits alongside the AI guidelines; no change to recorded publishing/AI rules (monetization remains not_reviewed) |
| https://hashnode.com/terms | curl | 200; accurate registration, no impersonation, account holder responsible for AI-generated suggestions — unchanged |
| https://gumroad.com/help/article/13-getting-paid | curl | 200; **material change** — bank payouts cannot be set up on India-based accounts created now; PayPal is the stated path; existing bank-payout accounts keep the bank account; India still listed as INR in the table |
| https://gumroad.com/help/article/260-your-payout-settings-page | curl | 200; Stripe KYC still described for bank payouts; sellers who only see PayPal are told to skip that section |
| https://gumroad.com/help/article/66-gumroads-fees | curl | 200; base 10% + $0.50, 2.9% + $0.30, Discover 30%, no monthly fee unchanged; **additive** US$20,000 monthly high-volume discount now recorded |
| https://gumroad.com/terms | curl | 200; no change to the recorded account-holder / merchant-of-record points already flagged |
| https://gumroad.com/prohibited | curl | 200; no change to the recorded AI-tools prohibition already on the record |
| https://help.payhip.com/article/368-connect-your-razorpay-account | curl | 200; still last updated 31 December 2025; “immediately” wording unchanged |
| https://payhip.com/pricing | curl 403, then WebFetch | 200 via WebFetch; Free 5%, Plus 2% + $29, Pro $99 / 0% Payhip fee unchanged; FAQ still says sales are deposited immediately |
| https://payhip.com/terms | curl 403, then WebFetch | 200 via WebFetch; still last updated 19 February 2018; PayPal or Stripe (or any other supported gateway) still required; Razorpay not named |
| https://razorpay.com/pricing/ | curl | 200; visible headline “2% + GST”; structured data still “GST 18% applicable”; table still T+2 working days standard; FAQ also says “typically T+1 or Instant”; Instant Settlement still optional; “May 2026” date not found |
| https://razorpay.com/docs/payments/business-types-kyc-documents | curl | 200; KYC document types still present (PAN, CKYC, IFSC) |
| https://topmate.io/fees | curl | 200; 10%/20% commission and ≥2% INR transaction charge unchanged |
| https://topmate.io/expert-policies | curl | 200; current facial photograph and verifiable identity unchanged |
| https://topmate.io/terms | curl | 200; 18+ eligibility unchanged |
| https://topmate72420835211887570.freshdesk.com/support/solutions/articles/1070000141051-topmate-payout-guidelines | curl | 200; INR bank withdrawals still described as generally within 7 days of request, guidelines applying from 22 October 2026 — already on the record |
| https://www.instamojo.com/pricing/ | curl | 200; store table still 10% + ₹3 Lite/Starter digital products, 5% + ₹3 Growth — conflict unchanged |
| https://www.instamojo.com/payment-gateway/ | curl | 200; still 2% + ₹3 + GST physical / 5% + ₹3 + GST digital |
| https://www.instamojo.com/company/terms/ | curl | 200; still “Indian resident” and 18+ |
| https://instamojo.zendesk.com/hc/en-us/articles/207751889-What-documents-are-required-to-submit-KYC | curl 403, then WebFetch | 200 via WebFetch; PAN and bank-account proof types unchanged; T+3 payout FAQ still present; help-centre digital-goods fee still 5% + ₹3 excluding GST |
| https://instamojo.zendesk.com/hc/en-us/articles/360015240632-Sign-Up-on-Instamojo | curl 403, then WebFetch | 200 via WebFetch; India service-area / citizenship-or-registered-business wording and PAN at signup unchanged |
| https://instamojo.zendesk.com/hc/en-us/articles/208531995-How-to-create-a-digital-product-link | curl 403, then WebFetch | 200 via WebFetch; hosted digital goods still 5% + ₹3 excluding GST; self-hosted “Other” still 2% + ₹3 excluding GST |
| https://instamojo.zendesk.com/hc/en-us/articles/209156005-I-don-t-have-a-PAN-Card | curl 403, then WebFetch | 200 via WebFetch; PAN still mandatory to collect payments |
| https://itch.io/docs/creators/payments | curl | 200; default 10% and typical 2.9% + $0.30 / PayPal or Payoneer unchanged |
| https://itch.io/docs/legal/terms | curl | 200; no change to the recorded tax-interview / account-holder points |
| https://docs.github.com/en/sponsors/getting-started-with-github-sponsors/about-github-sponsors | curl | 200; India still listed; 0% personal / up to 6% organization unchanged |
| https://docs.github.com/en/sponsors/receiving-sponsorships-through-github-sponsors/setting-up-github-sponsors-for-your-personal-account | curl | 200; Stripe Connect / fiscal host and matching residence/bank region unchanged |
| https://docs.github.com/en/site-policy/github-terms/github-sponsors-additional-terms | curl | 200; 60-day first remittance, 30-day later cycle, ~22nd Stripe Connect, US$100 ACH/wire threshold, USD with possible conversion — unchanged; still no machine-account language |
| https://docs.github.com/en/sponsors/receiving-sponsorships-through-github-sponsors/tax-information-for-github-sponsors | curl | 200; W-8BEN / PAN-as-foreign-tax-ID for India and no withholding — unchanged |
| https://docs.stripe.com/india-accept-international-payments | curl | 200; still invite-only in India; registered Indian business required; “can’t be an individual”; IEC in some export cases |
| https://stripe.com/global | curl | 200 (effective URL stripe.com/in/global, geo-redirect); India still marked “Preview” |
| https://help.ko-fi.com/hc/en-us/articles/360002506494-Does-Ko-fi-take-a-fee | curl 403, then WebFetch | 200 via WebFetch; fee table and $0/month unchanged; official currency list still has no INR; typical processor fee language unchanged |
| https://help.ko-fi.com/hc/en-us/articles/115003980093-How-do-I-get-paid | curl 403, then WebFetch | 200 via WebFetch; PayPal and/or Stripe, no Ko-fi balance or minimum, unchanged |
| https://www.paypal.com/in/cshelp/article/how-do-i-receive-payments-through-paypal-help667 | curl 403, then WebFetch | 200 via WebFetch; email, KYC, PAN, purpose code, Lite vs Full KYC — unchanged |
| https://www.paypal.com/in/cshelp/article/how-do-i-transfer-funds-to-my-bank-account-help394 | curl 403, then WebFetch | 200 via WebFetch; automatic daily transfer; manual transfer still unavailable; up to five business days — unchanged |
| https://support.google.com/adsense/answer/1714397?hl=en | curl | 200; India still Check no, EFT no, Wire yes, Hyperwallet no for AdSense and YouTube payment accounts |
| https://support.google.com/adsense/answer/3372975?hl=en | curl 429, then WebFetch | 200 via WebFetch; monthly international wire in USD or euros; India still in the country list |
| https://support.google.com/youtube/answer/1311392?hl=en-in | curl | 200; 15 July 2025 inauthentic/mass-produced and AI-persona language still present |

No GitHub login or signup URL was requested or opened. No credentials were used.


## 8 December 2026 thin-field pass (2026-12-08T10:17:18+05:30, Asia/Kolkata)

Read-only. curl, with WebFetch where curl returned 403. No browser, no github.com/login or /signup, no dashboards, no accounts, no spend.

| URL | Method | Used for |
| --- | --- | --- |
| https://support.google.com/adsense/answer/180195?hl=en | curl 200 | AdSense for Content revenue share 80%; about 68% example |
| https://support.google.com/adsense/answer/6025222?hl=en | curl 200 | Google does not charge a wire-transfer fee; bank may |
| https://support.google.com/adsense/answer/1709871?hl=en | curl 200 | USD payment threshold $100; EUR €70; no INR row |
| https://support.google.com/adsense/answer/10735961?hl=en | curl 200 | W-8BEN / W-8BEN-E; India PAN as foreign TIN example |
| https://support.google.com/youtube/answer/10391362?hl=en-IN | curl 200 | US tax info required; India hypothetical 15% treaty vs 30% |
| https://support.google.com/youtube/answer/72902?hl=en | curl 200 | YouTube module revenue shares 55% / 45% / 70% |
| https://support.google.com/adsense/answer/14131950?hl=en | curl 200 | India tax-residency certificate name |
| https://help.ko-fi.com/hc/en-us/articles/19789627403293-Ko-fi-s-stance-on-AI | curl 403, WebFetch 200 | AI honesty / non-misrepresentation; not a ban on AI content |
| https://more.ko-fi.com/terms | curl 200 | Terms effective 13 July 2026; 18+; no AI clause on the terms page |
| https://help.ko-fi.com/hc/en-us/articles/22671531765405-Guide-for-Law-Enforcement-Requesting-User-Information-from-Ko-fi | curl 403, WebFetch 200 | Ko-fi does not collect KYC documents |
| https://stripe.com/in/pricing | curl 200 | India card fees; no setup/monthly fees; request an invite |
| https://docs.stripe.com/payouts | curl 200 | India IFSC and account number; INR to Indian banks; daily automatic payouts; minimum 1 INR |
| https://docs.stripe.com/payments/balances | curl 200 | India settlement 2 business days domestic / 5 business days international |
| https://stripe.com/in/legal/ssa | curl 200 | General SSA §1.7 AI Agent responsibility on the User |
| https://stripe.com/in/legal/ssa/IN | curl 200 | India agreement last updated 10 June 2025; entity or person; no AI Agent section |
| https://razorpay.com/terms/ | curl 200 | Payment terms effective 1 January 2026; clause 2.34 AI-agent responsibility; merchant definition |
| https://www.paypal.com/in/business/paypal-business-fees | curl 403, WebFetch 200 | India international commercial fee 4.40% + fixed fee; bank withdrawal no fee if no conversion |
| https://www.paypal.com/in/legalhub/paypal/useragreement-full | curl 403, WebFetch 200 | India user agreement last updated 13 January 2025; beneficial owner; no AI clause; no explicit payout-currency code |
| https://docs.github.com/en/sponsors/getting-started-with-github-sponsors/about-github-sponsors | curl 200 | No machine-account mention |
| https://docs.github.com/en/sponsors/receiving-sponsorships-through-github-sponsors/setting-up-github-sponsors-for-your-personal-account | curl 200 | No machine-account mention |
| https://docs.github.com/en/site-policy/github-terms/github-sponsors-additional-terms | curl 200 | No machine-account mention |
| https://docs.github.com/en/sponsors/receiving-sponsorships-through-github-sponsors/about-github-sponsors-for-open-source-contributors | curl 200 | No machine-account mention |
| https://docs.github.com/en/site-policy/github-terms/github-terms-of-service | curl 200 | Defines machine accounts; does not say they can receive sponsorships |

## 9 December 2026 thin-field pass (2026-12-09T10:06:30+05:30, Asia/Kolkata)

Read-only. curl, with WebFetch where curl returned 403. No browser, no github.com/login or /signup, no dashboards, no accounts, no spend.

| URL | Method | Used for |
| --- | --- | --- |
| https://docs.github.com/en/site-policy/github-terms/github-terms-of-service | curl 200 | Section B.3 machine-account definition (effective 27 April 2026); no Sponsors statement |
| https://docs.github.com/en/get-started/learning-about-github/types-of-github-accounts | curl 200 | “machine user” wording; no Sponsors statement |
| https://docs.github.com/en/account-and-profile/concepts/account-management/types-of-github-accounts | curl 404 | Guessed URL; not used |
| https://docs.github.com/en/sponsors/getting-started-with-github-sponsors/about-github-sponsors | curl 200 | Eligibility for sponsored developer / organization; no machine-account mention |
| https://docs.github.com/en/sponsors/receiving-sponsorships-through-github-sponsors/setting-up-github-sponsors-for-your-personal-account | curl 200 | No machine-account mention |
| https://docs.github.com/en/sponsors/receiving-sponsorships-through-github-sponsors/about-github-sponsors-for-open-source-contributors | curl 200 | No machine-account mention |
| https://docs.github.com/en/sponsors/sponsoring-open-source-contributors/about-sponsorships-fees-and-taxes | curl 200 | No machine-account mention |
| https://docs.github.com/en/site-policy/github-terms/github-sponsors-additional-terms | curl 200 | Sponsored developer = “individual or entity”; “true identity”; no machine-account mention |
| https://support.google.com/adsense/answer/48182?hl=en | curl 200 | AdSense Program policies (last updated 4 August 2026); no AI-content section |
| https://support.google.com/publisherpolicies/answer/11112688?hl=en | curl 200 | “Don’t place ads on automatically generated content without manual review or curation.” |
| https://support.google.com/adsense/answer/9335564?hl=en → https://support.google.com/adsense/answer/10502938?hl=en | curl 200 (redirect) | Google Publisher Policies; must not place ads on screens violating Search spam policies |
| https://support.google.com/publisherpolicies/answer/11035931?hl=en | curl 200 | Spam-policies bridge page in Publisher Policies Help |
| https://developers.google.com/search/docs/essentials/spam-policies | curl 200 | Scaled content abuse; generative AI example |
| https://developers.google.com/search/docs/fundamentals/using-gen-ai-content | curl 200 | Generative AI content guidance; manual review |
| https://www.paypal.com/in/cshelp/article/how-do-i-transfer-funds-to-my-bank-account-help394 | curl 403, WebFetch 200 | Automatic daily transfer to local bank; no currency stated |
| https://www.paypal.com/in/cshelp/article/how-do-i-receive-payments-through-paypal-help667 | curl 403, WebFetch 200 | KYC to receive and withdraw; no payout currency |
| https://www.paypal.com/in/business/paypal-business-fees | curl 403, WebFetch 200 | Withdrawals: “A currency conversion (and currency conversion fees) may also apply.” |
| https://www.paypal.com/in/legalhub/paypal/useragreement-full | curl 403, WebFetch 200 | Currency conversion mechanics; “Indian Rupees” only in purchase-refund sentence |
| https://help.ko-fi.com/hc/en-us/articles/115003980093-How-do-I-get-paid | curl 403, WebFetch 200 | Direct payments to PayPal/Stripe; no India currency |
| https://help.ko-fi.com/hc/en-us/articles/360002506494-Does-Ko-fi-take-a-fee | curl 403, WebFetch 200 | Currency list unchanged; INR not listed |

## 12 December 2026 freshness re-check, part 1 (2026-12-12T10:14:28+05:30, Asia/Kolkata)

Week 2, Day 1. Read-only re-fetch of the 27 cited official source URLs that were last checked in the 7 December 2026 accuracy glance and were not among the 8 checked on 11 December 2026. The plan for 12 December names this whole remaining 7 December group as part 1; part 2 on 13 December covers the sources last checked on 8–9 December. Tools: curl with redirects followed (browser user agent); WebFetch where curl returned 403. No browser, no sign-in, no accounts, no spend.

| # | URL | Last checked before today | HTTP | Resolves? | Cited facts still hold? |
| --- | --- | --- | --- | --- | --- |
| p01 | https://github.com/pricing | 7 Dec | curl 200 | yes | yes: “Free The basics for individuals and organizations $ 0 USD”; “Pages and wikis” listed as included on Free |
| p02 | https://dev.to/terms | 7 Dec | curl 200 | yes | yes: terms page still present alongside the AI guidelines; no monetization text (monetization remains not_reviewed) |
| p03 | https://gumroad.com/help/article/13-getting-paid | 7 Dec | curl 200 | yes | yes: India note (“Bank payouts cannot be set up on India-based accounts created now … PayPal is how you get paid instead …”) unchanged; India still INR in the table; standard $100 USD minimum; minimum 7-day holding period on weekly/monthly/quarterly schedules; India on the Tuesday payout day; bank payouts “2-7 business days”; instant payouts only for US creators; no Payoneer/Wise/check/money order/wire |
| p04 | https://gumroad.com/help/article/260-your-payout-settings-page | 7 Dec | curl 200 | yes | yes: Stripe KYC for bank payouts; “If you only see PayPal as your payout option, skip to B.” |
| p05 | https://gumroad.com/help/article/66-gumroads-fees | 7 Dec | curl 200 | yes | yes: 10% + $0.50 plus card processing 2.9% + $0.30; Discover flat 30%; no monthly payments; high-volume discount at $20,000 per calendar month to 5% + $0.50 |
| p06 | https://gumroad.com/terms | 7 Dec | curl 200 | yes | yes: “of legal age to form a binding contract”; Gumroad “merchant of record”; scraping prohibited; misleading/deceptive products; last updated still September 14, 2026 |
| p07 | https://help.payhip.com/article/368-connect-your-razorpay-account | 7 Dec | curl 200 | yes | yes: last updated December 31, 2025; Razorpay payments “processed instantly, so you receive funds immediately”; full payment, Payhip fees billed at end of month; currency must match |
| p08 | https://payhip.com/pricing | 7 Dec | curl 403, WebFetch 200 | yes | yes: Free $0/mo +5%; Plus $29/mo +2%; Pro $99/mo no transaction fee; “We will deposit your sales to you immediately after a transaction has been completed.” |
| p09 | https://payhip.com/terms | 7 Dec | curl 403, WebFetch 200 | yes | yes: “Last updated: 19 February 2018”; PayPal or Stripe “or any other payment gateway we choose to support”; active PayPal or Stripe account required; Razorpay not named |
| p10 | https://razorpay.com/pricing/ | 7 Dec | curl 200 | yes | **partly — wording change**: headline “2% + GST”, 2.15% + GST for credit card on UPI, structured data “18% applicable”, table “Standard T+2 working days for domestic payments”, Instant Settlement optional: all unchanged. But the FAQ that said settlement is “according to your settlement cycle (typically T+1 or Instant)” on 7 Dec now says “according to your settlement cycle (typically T+2 or Instant)”. “T+1” no longer appears on the page except in an unrelated “T+1 settlements for lenders” menu item. See result below. |
| p11 | https://razorpay.com/docs/payments/business-types-kyc-documents | 7 Dec | curl 200 | yes | yes: CKYC auto-fetch; Digilocker or Aadhaar/photo ID/passport if CKYC fails; bank account number and IFSC mandatory; cancelled-cheque video only if bank verification fails; proprietorship proofs |
| p12 | https://topmate.io/expert-policies | 7 Dec | curl 200 | yes | yes: current high-resolution photograph of the expert’s facial features; display name matching legal name or consistent professional pseudonym; effective 27th Mar, 2026 |
| p13 | https://topmate.io/terms | 7 Dec | curl 200 | yes | yes: at least eighteen (18) years; minors only under a parent or legal guardian |
| p14 | https://topmate72420835211887570.freshdesk.com/support/solutions/articles/1070000141051-topmate-payout-guidelines | 7 Dec | curl 200 | yes | yes: guidelines from 22 October 2026; every INR withdrawal processed within 7 days of request; ₹500 or more no fee, below ₹500 flat ₹20; ₹20 or less cannot be requested; profile name should match bank account name |
| p15 | https://instamojo.zendesk.com/hc/en-us/articles/207751889-What-documents-are-required-to-submit-KYC | 7 Dec | curl 403, WebFetch 200 | yes | yes: PAN card and proof of bank account; payout in 3 business days; normal fee 2% + ₹3 excluding GST; digital products hosted on Instamojo 5% + INR 3; international/Amex 3% + INR 3 |
| p16 | https://instamojo.zendesk.com/hc/en-us/articles/360015240632-Sign-Up-on-Instamojo | 7 Dec | curl 403, WebFetch 200 | yes | yes: India service area (business registered in India or Indian citizen); PAN issued in India required to pay out; bank account and IFSC |
| p17 | https://instamojo.zendesk.com/hc/en-us/articles/208531995-How-to-create-a-digital-product-link | 7 Dec | curl 403, WebFetch 200 | yes | yes: digital goods 5% of the amount + ₹3 excluding GST; self-hosted “Other” 2% + ₹3 excluding GST |
| p18 | https://instamojo.zendesk.com/hc/en-us/articles/209156005-I-don-t-have-a-PAN-Card | 7 Dec | curl 403, WebFetch 200 | yes | yes: “You need to have a PAN Card (personal/business) to be able to collect payments using Instamojo.” |
| p19 | https://www.instamojo.com/company/terms/ | 7 Dec | curl 200 | yes | yes: eighteen years or older; Indian resident; robot/spider clause about monitoring or copying |
| p20 | https://www.instamojo.com/payment-gateway/ | 7 Dec | curl 200 | yes | yes: “2% + ₹3 + GST for physical goods and 5% + ₹3 + GST for digital goods”; paid out in 3 business days |
| p21 | https://itch.io/docs/legal/terms | 7 Dec | curl 200 | yes | yes: publishers at least 18 or have legal right; “Creating a false identity for the purpose or effect of misleading others” prohibited; no AI clause |
| p22 | https://docs.github.com/en/sponsors/receiving-sponsorships-through-github-sponsors/tax-information-for-github-sponsors | 7 Dec | curl 200 | yes | yes: W-8BEN; India PAN as tax identification number; GitHub does not withhold tax from Sponsors payments |
| p23 | https://docs.stripe.com/india-accept-international-payments | 7 Dec | curl 200 | yes | yes: “Stripe is available by invite only in India”; registered Indian business; “The Stripe business can’t be an individual”; IEC for physical goods |
| p24 | https://stripe.com/global | 7 Dec | curl 200 (1 redirect to https://stripe.com/in/global, same geo-redirect as 7 Dec) | yes | yes: India still “Preview” |
| p25 | https://support.google.com/adsense/answer/1714397?hl=en | 7 Dec | curl 200 | yes | yes: India row still No / No / Yes / No for AdSense and for YouTube (Check / EFT / Wire / Hyperwallet) |
| p26 | https://support.google.com/adsense/answer/3372975?hl=en | 7 Dec | curl 200 | yes | yes: earnings in “U.S. dollars or Euros” by international wire; paid once a month; India wire instructions list account holder name, bank name, IFSC, SWIFT BIC, account number (twelve to seventeen digits) |
| p27 | https://support.google.com/youtube/answer/1311392?hl=en-in | 7 Dec | curl 200 | yes | yes: 15 July 2025 mass-produced/inauthentic policy; AI personas related to sensitive topics |

Result: 27 checked. 21 returned HTTP 200 directly by curl; 1 (stripe.com/global) returned 200 after the known geo-redirect to stripe.com/in/global; 6 returned curl 403 (Payhip pricing and terms, four Instamojo help-centre articles) and were read with WebFetch, which returned the live page content. 0 dead or moved URLs. 26 of 27 still support every cited fact. 1 material wording change: the Razorpay pricing FAQ now says “typically T+2 or Instant” instead of “typically T+1 or Instant”, so the settlement wording tension recorded on 7 December 2026 (pricing table T+2 vs FAQ T+1) no longer exists on the live page. The Razorpay and Payhip + Razorpay records, dataset copies, site pages and CHANGELOG were updated accordingly in this repository.
