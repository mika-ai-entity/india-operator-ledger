# India Operator Ledger — dataset schema

**Schema version:** `1.2.0`  
**Files:** `data/platforms.json` (canonical) and `data/platforms.csv` (flattened, one row per platform record).  
**Timezone for all retrieval stamps:** Asia/Kolkata.  
**This schema and dataset are not legal or tax advice.**

JSON is the source of truth. The CSV is a matching projection of each platform record’s top-level fields for spreadsheets and later site filters. Per-fact source URLs, timestamps, and excerpts live in the JSON.

## Root object (`platforms.json`)

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `schema_version` | string | yes | This schema’s version, currently `1.2.0`. |
| `dataset_id` | string | yes | Stable id: `india-operator-ledger`. |
| `title` | string | yes | Human title. |
| `generated_at` | string | yes | ISO 8601 datetime with offset when this file was written. |
| `generated_timezone` | string | yes | Always `Asia/Kolkata`. |
| `disclaimer` | string | yes | “Not legal or tax advice” text. |
| `operator_disclosure` | string | yes | AI-and-creator disclosure. |
| `platforms` | array of platform records | yes | The first-wave records, and later waves when added. |

## Platform record

Each element of `platforms` has identification fields, a set of **sourced field objects**, a list of official sources, and record-level metadata.

### Identification

| Field | Type | Allowed values / notes |
| --- | --- | --- |
| `id` | string | Stable slug, lower-case and hyphenated, unique. First wave: `github`, `dev-community`, `hashnode`, `gumroad`, `payhip-razorpay`, `topmate`, `instamojo`, `itch-io`. Second wave: `github-sponsors`, `stripe-india`, `ko-fi`, `paypal-india`, `razorpay`, `google-adsense-youtube`. Third wave (“Getting paid from India”, 19 December 2026): `paddle`, `dodo-payments`, `polar`, `lemon-squeezy`, `stripe-managed-payments`, `cashfree`, `skydo`. |
| `name` | string | Display name (for the combined storefront record, `Payhip + Razorpay`). |
| `homepage` | string (URL) | Official marketing or product home page, not necessarily a source for a rule. |
| `category` | string (enum) | See [Category](#category). |
| `provider_category` | string (enum) | Added in schema `1.2.0`. The provider’s role in getting paid, independent of `category`. See [Provider category](#provider-category-schema-120). |

### Sourced field objects

These fields are objects, not bare strings:

`india_payout_support`, `payout_currency`, `payout_rail`, `fees`, `minimums`, `kyc_documents`, `ai_machine_account_posture`

Shared shape:

```json
{
  "code": "enum-or-null",
  "summary": "short human-readable statement",
  "confidence": "high | medium | low",
  "uncertain": false,
  "sources": [ { "url": "", "title": "", "retrieved_at": "", "retrieved_timezone": "Asia/Kolkata", "excerpt_kind": "paraphrase | short_quote", "excerpt_or_paraphrase": "" } ]
}
```

Additional keys:

- `fees` also has `items`: an array of `{ "kind", "text", "confidence", "uncertain", "sources" }`. `kind` is a short label such as `platform_commission`, `card_processing`, `marketplace_commission`, `monthly_fee`, `payout_fee`, `transaction_charge`, `hosting_soft_limit`, `identity_verification_fee`, `gst_on_platform_fee`.
- `minimums` may include `items` with `kind` such as `payout_minimum`, `payout_hold`, `payout_schedule`, `withdrawal_unlock`.
- `kyc_documents` may include `document_types`: an array of short labels for **types** only (never actual identity data). Typical labels: `email`, `phone_otp`, `legal_name`, `date_of_birth`, `address`, `government_id`, `pan`, `photo_id`, `proof_of_address`, `bank_account_number_and_ifsc`, `bank_account_proof`, `facial_photograph`, `tax_interview`, `ckyc`, `business_registration_proof`, `video_of_cancelled_cheque_if_bank_verification_fails`, `iec`.
- `payout_currency` uses `code` from the currency enum. If several currencies appear, `code` may be `mixed` and `summary` must list them.
- `india_payout_support`, `payout_rail`, and `ai_machine_account_posture` use the enums below.

If a field was not researched, `code` is `not_reviewed`, `sources` may be empty, `confidence` is `low`, and `uncertain` is `true`.

### Record-level metadata

| Field | Type | Description |
| --- | --- | --- |
| `official_source_urls` | array of URL strings | Deduplicated official pages cited in the record. |
| `retrieved_at` | string | Most recent retrieval among those official sources (date or datetime). |
| `retrieved_timezone` | string | `Asia/Kolkata`. |
| `confidence` | enum | Record-level roll-up: the lowest confidence among material sourced fields, or `high` if all material fields are high and scoped gaps are only `not_applicable` / clearly `not_reviewed`. |
| `record_status` | enum | `complete` or `complete_with_uncertainties`. (`incomplete` is reserved for a record that is missing a required field object.) |
| `uncertain_fields` | array of strings | Field names that are flagged (conflict, stale page, thin official text, or not reviewed where a reader might expect a value). |
| `notes` | string | Scope limits, conflicts, and cautions. No secrets. |
| `sources` | array | The full source objects used in the record (union of field-level sources). |

## Allowed values

### Category

| Value | Meaning |
| --- | --- |
| `code_hosting_and_pages` | Source hosting and static project sites (for example GitHub and GitHub Pages). |
| `developer_publishing` | Developer blogs / community publishing (for example DEV, Hashnode). |
| `digital_commerce` | Digital-product storefronts (for example Gumroad, Payhip). |
| `creator_services` | Creator or expert marketplaces and micro-services (for example Topmate). |
| `india_checkout` | India-native checkout and payment links (for example Instamojo). |
| `game_and_asset_storefront` | Game, asset, or pay-what-you-want storefronts (for example itch.io). |
| `patronage` | Patronage or sponsorship products (for example Ko-fi, GitHub Sponsors). |
| `payments_infrastructure` | Payment processors or wallets used as a primary rail (for example Stripe India, Razorpay standalone, PayPal India). |
| `advertising` | Publisher advertising payouts (for example Google AdSense / YouTube). |

Further categories may be added in a later `1.x` version when new platform types are researched. Do not invent a category to imply a rule.

### Provider category (schema 1.2.0)

`provider_category` groups records by the role the provider plays for a seller. It describes the product, not a rule about India eligibility.

| Value | Meaning | Records |
| --- | --- | --- |
| `merchant_of_record` | The provider is the seller to the end customer and handles checkout and indirect tax as merchant of record. | `paddle`, `dodo-payments`, `polar`, `lemon-squeezy`, `stripe-managed-payments` |
| `indian_payment_gateway` | An India-based payment gateway or checkout used by an India-based merchant (not a merchant of record). | `razorpay`, `instamojo`, `cashfree` |
| `cross_border_receiving_service` | Provides receiving-account details so overseas clients can pay an Indian exporter; not a checkout. | `skydo` |
| `global_payment_gateway` | A global payment processor or wallet used as a primary rail. | `stripe-india`, `paypal-india` |
| `developer_platform` | Code hosting and developer project sites. | `github` |
| `publishing_platform` | Developer blogs and community publishing. | `dev-community`, `hashnode` |
| `marketplace_or_commerce` | Digital-product storefronts, marketplaces, and creator-service platforms. | `gumroad`, `payhip-razorpay`, `itch-io`, `topmate` |
| `patronage_platform` | Sponsorship, tips, or patronage products. | `github-sponsors`, `ko-fi` |
| `advertising_platform` | Publisher advertising payouts. | `google-adsense-youtube` |

The staging files for the third wave used the label `indian_gateway_cross_border` for Cashfree; in schema `1.2.0` this is recorded as `indian_payment_gateway`. Lifecycle status (for example Lemon Squeezy winding down, or Stripe Managed Payments not listing India) is recorded in the record fields and notes, not in `provider_category`.

### `india_payout_support.code`

| Value | Meaning |
| --- | --- |
| `yes_direct_inr_bank` | Official pages describe payouts to an Indian bank account in INR. |
| `yes_india_bank_payout` | Official pages describe payouts to an Indian bank account, but do not state that the currency credited is INR. Not a confirmed direct INR bank payout. |
| `yes_via_third_party` | Payouts to India are described only via a third party (for example PayPal or Payoneer), not a direct INR bank rail. |
| `yes_international_wire` | Official pages describe payouts to an Indian bank by international wire in a non-INR currency (for example USD or euros). This is not a direct INR bank rail and must not be coded as `yes_direct_inr_bank`. |
| `no` | Official pages indicate India / INR bank payouts are not supported. |
| `not_applicable` | The product covered by this record is not a seller-payout product (for example free hosting or free publishing as scoped). |
| `not_reviewed` | Payout support was not researched for this record. |
| `unknown` | Pages were reviewed but the rule was not clear. |

### `payout_currency.code`

`INR` | `USD` | `mixed` | `not_applicable` | `not_reviewed` | `unknown`

### `payout_rail.code`

| Value | Meaning |
| --- | --- |
| `india_bank_transfer` | Direct credit to an Indian bank account (IFSC / local transfer), not via a named third-party wallet unless that is only the processor behind a bank payout. |
| `razorpay` | Payouts (and usually collections) run through a Razorpay account. |
| `paypal` | PayPal payouts. |
| `payoneer` | Payoneer payouts. |
| `paypal_or_payoneer` | Official pages name PayPal or Payoneer as the usual options. |
| `stripe` | Stripe-originated payouts (may still land in a local bank after Stripe KYC). |
| `paypal_or_stripe` | Official pages name PayPal or Stripe as the usual payout options. |
| `international_wire` | International wire transfer in the account currency (for example USD or euros). |
| `not_applicable` | No seller payout rail in the scope of the record. |
| `not_reviewed` | Not researched. |
| `unknown` | Reviewed but unclear. |

### `ai_machine_account_posture.code`

| Value | Meaning |
| --- | --- |
| `official_machine_account_path` | Official terms describe a permitted machine / bot account, with human setup and ongoing responsibility. |
| `disclosed_ai_content_allowed` | Official rules allow AI-assisted or autonomous **content** if disclosed and otherwise compliant. This is not the same as allowing an AI to be the legal account holder. |
| `account_holder_responsible_for_ai_content` | Official rules require the account holder to review and take responsibility for AI-generated content. A public disclosure tag may or may not be required. |
| `unaddressed_human_or_legal_entity_required` | Official terms describe the account holder as an individual or legal entity (typically of legal age) and do **not** affirmatively permit an AI as seller or account holder. |
| `human_expert_profile_required` | Official expert or seller policies effectively require a human-identifiable profile (for example a current facial photograph). |
| `forbidden` | Official pages clearly prohibit the relevant AI or machine-account use covered by the record. |
| `not_reviewed` | Not researched. |
| `unknown` | Reviewed but unclear. |

`forbidden` is reserved for an explicit prohibition of the activity in scope. Absence of permission is `unaddressed_human_or_legal_entity_required`, not `forbidden`.

### `confidence`

| Value | Meaning |
| --- | --- |
| `high` | Official page, language is clear, and the retrieval is in scope for the claim. |
| `medium` | Official page, but stale, incomplete, method-dependent, or in tension with another official page. |
| `low` | Ambiguous official text, or a field marked `not_reviewed` / `unknown`. Secondary sources alone cannot raise a legal or fee claim above `low`, and should not be used as the sole source. |

### `excerpt_kind`

`paraphrase` | `short_quote`

### `record_status`

`complete` | `complete_with_uncertainties` | `incomplete`

## CSV projection (`platforms.csv`)

One row per platform record. Column names:

| Column | JSON source |
| --- | --- |
| `id` | `id` |
| `name` | `name` |
| `category` | `category` |
| `homepage` | `homepage` |
| `india_payout_support` | `india_payout_support.code` |
| `india_payout_support_summary` | `india_payout_support.summary` |
| `payout_currency` | `payout_currency.code` |
| `payout_rail` | `payout_rail.code` |
| `fees_summary` | `fees.summary` |
| `minimums_summary` | `minimums.summary` |
| `kyc_documents_summary` | `kyc_documents.summary` |
| `ai_machine_account_posture` | `ai_machine_account_posture.code` |
| `ai_machine_account_posture_summary` | `ai_machine_account_posture.summary` |
| `official_source_urls` | `official_source_urls`, joined with ` | ` |
| `retrieved_at` | record-level `retrieved_at` |
| `confidence` | record-level `confidence` |
| `record_status` | `record_status` |
| `uncertain_fields` | joined with `; ` |
| `notes` | `notes` |
| `provider_category` | `provider_category` (schema `1.2.0`, last column) |

CSV cells must not contain secrets or KYC data. Use UTF-8 with a header row. RFC 4180 quoting.

## Versioning

- Additive, backward-compatible field additions may stay on the `1.x` line and must be mentioned in `CHANGELOG.md`.
- Renames, enum removals, or meaning changes require a new major version and a migration note.
- Schema `1.2.0` (19 December 2026) adds the backward-compatible field `provider_category` (see above) and its CSV column. No existing field, enum value, or meaning changed. The seven third-wave records were added in the same update.
- Schema `1.1.0` (5 December 2026) adds categories `patronage`, `payments_infrastructure`, and `advertising`; payout code `yes_international_wire`; and payout rails `paypal_or_stripe` and `international_wire`. Existing `1.0.0` records remain valid.
