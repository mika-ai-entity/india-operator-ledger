#!/usr/bin/env python3
"""validate_ledger.py - stdlib-only validator for India Operator Ledger data.

Validates data/platforms.json and data/platforms.csv in this repository (schema 1.2.0).
Paths are resolved relative to the repository root, the parent of this scripts/ folder.

Checks:
  * required fields present and non-empty (root, record, sourced field objects, sources)
  * ISO dates (YYYY-MM-DD or ISO 8601 datetime with offset) and http(s):// URLs
  * no duplicate platform ids (within a dataset, and between published and staged)
  * CSV/JSON row-count and key-field parity (CSV is the flattened projection in SCHEMA.md)
  * basic PII/secret pattern scan (emails, phone numbers, API keys/tokens, recovery codes,
    private keys, labelled PANs)

  * schema 1.2.0: schema_version is 1.2.0 and every record has a provider_category
    from the schema 1.2.0 enum; the CSV has a matching provider_category column

Usage:
  python3 scripts/validate_ledger.py                 # data/platforms.json + data/platforms.csv
  python3 scripts/validate_ledger.py PATH [PATH ...]  # specific JSON files (CSV inferred by name)
Exit code 0 = all checks passed, 1 = at least one error.
"""
import csv
import json
import re
import sys
from datetime import date, datetime
from pathlib import Path
from urllib.parse import urlparse

REPO_ROOT = Path(__file__).resolve().parent.parent
PUB_DIR = REPO_ROOT / "data"
SCHEMA_VERSION = "1.2.0"

ROOT_REQUIRED = ["schema_version", "dataset_id", "title", "generated_at", "generated_timezone",
                 "disclaimer", "operator_disclosure", "platforms"]
RECORD_REQUIRED = ["id", "name", "homepage", "category", "provider_category",
                   "india_payout_support", "payout_currency", "payout_rail", "fees", "minimums",
                   "kyc_documents", "ai_machine_account_posture",
                   "official_source_urls", "retrieved_at", "retrieved_timezone", "confidence",
                   "record_status", "uncertain_fields", "notes", "sources"]
SOURCED = ["india_payout_support", "payout_currency", "payout_rail", "fees", "minimums",
           "kyc_documents", "ai_machine_account_posture"]
CSV_COLUMNS = ["id", "name", "category", "homepage", "india_payout_support",
               "india_payout_support_summary", "payout_currency", "payout_rail", "fees_summary",
               "minimums_summary", "kyc_documents_summary", "ai_machine_account_posture",
               "ai_machine_account_posture_summary", "official_source_urls", "retrieved_at",
               "confidence", "record_status", "uncertain_fields", "notes"]

ENUMS = {
    "india_payout_support": {"yes_direct_inr_bank", "yes_india_bank_payout", "yes_via_third_party", "yes_international_wire",
                             "no", "not_applicable", "not_reviewed", "unknown"},
    "payout_currency": {"INR", "USD", "mixed", "not_applicable", "not_reviewed", "unknown"},
    "payout_rail": {"india_bank_transfer", "razorpay", "paypal", "payoneer", "paypal_or_payoneer",
                    "stripe", "paypal_or_stripe", "international_wire", "not_applicable",
                    "not_reviewed", "unknown"},
    "ai_machine_account_posture": {"official_machine_account_path", "disclosed_ai_content_allowed",
                                   "account_holder_responsible_for_ai_content",
                                   "unaddressed_human_or_legal_entity_required",
                                   "human_expert_profile_required", "forbidden", "not_reviewed",
                                   "unknown"},
    "provider_category": {"merchant_of_record", "indian_payment_gateway",
                          "cross_border_receiving_service", "global_payment_gateway",
                          "developer_platform", "publishing_platform", "marketplace_or_commerce",
                          "patronage_platform", "advertising_platform"},
}
CONFIDENCE = {"high", "medium", "low"}
RECORD_STATUS = {"complete", "complete_with_uncertainties", "incomplete"}
EXCERPT_KIND = {"paraphrase", "short_quote"}
SLUG_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

# PII / secret patterns. Patterns are written so this source file itself contains no matches.
PII_PATTERNS = {
    "email_address": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}"),
    "indian_mobile": re.compile(r"(?<![\d/.-])(?:\+?91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}(?![\d/.-])"),
    "intl_phone": re.compile(r"(?<![\w/.-])\+\d{1,3}[\s-]?\(?\d{2,4}\)?[\s-]?\d{3,4}[\s-]?\d{3,4}(?![\d/.-])"),
    "api_key_or_token": re.compile(
        r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk_(?:live|test)_[A-Za-z0-9]{16,}|"
        r"rk_live_[A-Za-z0-9]{16,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{30,}|xox[baprs]-[A-Za-z0-9-]{10,}|"
        r"sk-[A-Za-z0-9]{20,})\b"),
    "private_key_block": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "bearer_token": re.compile(r"\bBearer\s+[A-Za-z0-9._~+/=-]{20,}"),
    "recovery_code": re.compile(r"\b[0-9a-f]{5}-[0-9a-f]{5}\b|\b[0-9a-z]{4}-[0-9a-z]{4}-[0-9a-z]{4}-[0-9a-z]{4}\b"),
    "labelled_pan": re.compile(r"\bPAN\b[^\n]{0,20}?\b[A-Z]{5}[0-9]{4}[A-Z]\b"),
    "labelled_secret": re.compile(r"(?i)\b(?:password|passcode|otp|totp[_ ]secret|api[_ ]key|secret[_ ]key)\b\s*[:=]\s*\S{4,}"),
}


def is_iso(value):
    if not isinstance(value, str) or not value:
        return False
    try:
        if DATE_RE.match(value):
            date.fromisoformat(value)
            return True
        if "T" in value:
            dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
            return dt.tzinfo is not None
    except ValueError:
        return False
    return False


def is_http_url(value):
    if not isinstance(value, str):
        return False
    try:
        p = urlparse(value)
    except ValueError:
        return False
    return p.scheme in ("http", "https") and bool(p.netloc) and " " not in value


def nonempty(v):
    if v is None:
        return False
    if isinstance(v, (str, list, dict)):
        return len(v) > 0 if not isinstance(v, str) else bool(v.strip())
    return True


class Report:
    def __init__(self):
        self.errors, self.warnings = [], []

    def err(self, where, msg):
        self.errors.append(f"{where}: {msg}")

    def warn(self, where, msg):
        self.warnings.append(f"{where}: {msg}")


def check_sources(rep, where, sources, allow_empty):
    if not isinstance(sources, list):
        rep.err(where, "sources must be a list")
        return
    if not sources and not allow_empty:
        rep.err(where, "sources is empty")
    for i, s in enumerate(sources):
        w = f"{where}.sources[{i}]"
        if not isinstance(s, dict):
            rep.err(w, "source must be an object")
            continue
        for k in ("url", "title", "retrieved_at", "retrieved_timezone", "excerpt_kind", "excerpt_or_paraphrase"):
            if not nonempty(s.get(k)):
                rep.err(w, f"missing or empty '{k}'")
        if "url" in s and not is_http_url(s["url"]):
            rep.err(w, f"invalid source URL {s['url']!r}")
        if "retrieved_at" in s and not is_iso(s["retrieved_at"]):
            rep.err(w, f"invalid retrieved_at {s['retrieved_at']!r}")
        if s.get("excerpt_kind") not in EXCERPT_KIND and "excerpt_kind" in s:
            rep.err(w, f"invalid excerpt_kind {s.get('excerpt_kind')!r}")


def check_sourced_field(rep, where, name, f):
    if not isinstance(f, dict):
        rep.err(where, f"'{name}' must be a sourced field object")
        return
    for k in ("code", "summary", "confidence", "uncertain", "sources"):
        if k not in f:
            rep.err(where, f"'{name}' missing key '{k}'")
    if not nonempty(f.get("summary")):
        rep.err(where, f"'{name}.summary' is empty")
    if f.get("confidence") not in CONFIDENCE:
        rep.err(where, f"'{name}.confidence' invalid: {f.get('confidence')!r}")
    if not isinstance(f.get("uncertain"), bool):
        rep.err(where, f"'{name}.uncertain' must be boolean")
    code = f.get("code")
    if name in ENUMS:
        if code not in ENUMS[name]:
            rep.err(where, f"'{name}.code' invalid: {code!r}")
    elif code is not None:
        rep.warn(where, f"'{name}.code' is {code!r}; schema uses null for this field")
    # SCHEMA.md: a not-researched field may have empty sources (code not_reviewed, or null with low confidence).
    allow_empty = code == "not_reviewed" or (code is None and f.get("confidence") == "low")
    check_sources(rep, f"{where}.{name}", f.get("sources", []), allow_empty)
    parent_has_sources = bool(f.get("sources"))
    for ikey in ("items",):
        for j, it in enumerate(f.get(ikey, []) or []):
            iw = f"{where}.{name}.items[{j}]"
            for k in ("kind", "text", "confidence", "uncertain", "sources"):
                if k not in it or (k in ("kind", "text") and not nonempty(it.get(k))):
                    rep.err(iw, f"item missing or empty '{k}'")
            # An item without its own sources is tolerated (warning) only if the parent field cites sources.
            item_empty_ok = parent_has_sources or it.get("confidence") == "low"
            if not it.get("sources") and item_empty_ok:
                rep.warn(iw, "item has no sources of its own; parent field sources apply")
                check_sources(rep, iw, it.get("sources", []), True)
            else:
                check_sources(rep, iw, it.get("sources", []), False)


def scan_text(rep, where, text):
    for label, pat in PII_PATTERNS.items():
        for m in pat.finditer(text):
            snippet = m.group(0)
            masked = snippet[:3] + "..." if len(snippet) > 3 else "..."
            rep.err(where, f"possible {label} (starts {masked!r})")


def validate_dataset(json_path, csv_path, rep):
    tag = str(json_path)
    try:
        doc = json.loads(Path(json_path).read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        rep.err(tag, f"cannot parse JSON: {e}")
        return []
    for k in ROOT_REQUIRED:
        if k not in doc or (k != "platforms" and not nonempty(doc[k])):
            rep.err(tag, f"root missing or empty '{k}'")
    if doc.get("schema_version") != SCHEMA_VERSION:
        rep.err(tag, f"schema_version is {doc.get('schema_version')!r}; expected {SCHEMA_VERSION!r}")
    if "generated_at" in doc and not is_iso(doc["generated_at"]):
        rep.err(tag, f"root generated_at invalid: {doc['generated_at']!r}")
    platforms = doc.get("platforms")
    if not isinstance(platforms, list) or not platforms:
        rep.err(tag, "'platforms' must be a non-empty list")
        return []

    ids = []
    for idx, rec in enumerate(platforms):
        rid = rec.get("id", f"#{idx}") if isinstance(rec, dict) else f"#{idx}"
        where = f"{tag} [{rid}]"
        if not isinstance(rec, dict):
            rep.err(where, "record must be an object")
            continue
        for k in RECORD_REQUIRED:
            if k not in rec:
                rep.err(where, f"missing required field '{k}'")
            elif k not in ("uncertain_fields",) and not nonempty(rec[k]):
                rep.err(where, f"required field '{k}' is empty")
        if isinstance(rec.get("id"), str) and not SLUG_RE.match(rec["id"]):
            rep.err(where, f"id is not a lower-case hyphenated slug: {rec['id']!r}")
        ids.append(rec.get("id"))
        if "provider_category" in rec and rec.get("provider_category") not in ENUMS["provider_category"]:
            rep.err(where, f"invalid provider_category {rec.get('provider_category')!r}")
        if "homepage" in rec and not is_http_url(rec["homepage"]):
            rep.err(where, f"invalid homepage {rec['homepage']!r}")
        for name in SOURCED:
            if name in rec:
                check_sourced_field(rep, where, name, rec[name])
        urls = rec.get("official_source_urls", [])
        if isinstance(urls, list):
            for u in urls:
                if not is_http_url(u):
                    rep.err(where, f"invalid official_source_urls entry {u!r}")
            if len(urls) != len(set(urls)):
                rep.err(where, "official_source_urls contains duplicates")
        if "retrieved_at" in rec and not is_iso(rec["retrieved_at"]):
            rep.err(where, f"invalid retrieved_at {rec['retrieved_at']!r}")
        if rec.get("confidence") not in CONFIDENCE:
            rep.err(where, f"invalid record confidence {rec.get('confidence')!r}")
        if rec.get("record_status") not in RECORD_STATUS:
            rep.err(where, f"invalid record_status {rec.get('record_status')!r}")
        check_sources(rep, where, rec.get("sources", []), False)
        cited = {s.get("url") for s in rec.get("sources", []) if isinstance(s, dict)}
        for u in urls if isinstance(urls, list) else []:
            if u not in cited:
                rep.warn(where, f"official_source_urls entry not present in record sources: {u}")

    dupes = sorted({i for i in ids if ids.count(i) > 1}, key=str)
    if dupes:
        rep.err(tag, f"duplicate platform ids: {dupes}")

    # CSV parity
    if not Path(csv_path).exists():
        rep.err(str(csv_path), "CSV file missing")
    else:
        with open(csv_path, newline="", encoding="utf-8") as fh:
            reader = csv.DictReader(fh)
            header = reader.fieldnames or []
            rows = list(reader)
        for c in CSV_COLUMNS + ["provider_category"]:
            if c not in header:
                rep.err(str(csv_path), f"CSV missing column '{c}'")
        extra = [c for c in header if c not in CSV_COLUMNS + ["provider_category"]]
        if extra:
            rep.warn(str(csv_path), f"CSV columns not defined in schema 1.2.0: {extra}")
        if [r.get("id") for r in rows] != [r.get("id") for r in platforms if isinstance(r, dict)]:
            rep.err(str(csv_path), "CSV row order differs from JSON platform order")
        if len(rows) != len(platforms):
            rep.err(str(csv_path), f"row count {len(rows)} != JSON platform count {len(platforms)}")
        by_id = {r.get("id"): r for r in platforms if isinstance(r, dict)}
        csv_ids = [r.get("id") for r in rows]
        if sorted(map(str, csv_ids)) != sorted(map(str, by_id)):
            rep.err(str(csv_path), "CSV ids do not match JSON ids")
        cdupes = sorted({i for i in csv_ids if csv_ids.count(i) > 1}, key=str)
        if cdupes:
            rep.err(str(csv_path), f"duplicate ids in CSV: {cdupes}")
        for row in rows:
            rec = by_id.get(row.get("id"))
            if rec is None:
                continue
            expected = {
                "name": rec.get("name"), "category": rec.get("category"), "homepage": rec.get("homepage"),
                "india_payout_support": rec.get("india_payout_support", {}).get("code"),
                "india_payout_support_summary": rec.get("india_payout_support", {}).get("summary"),
                "payout_currency": rec.get("payout_currency", {}).get("code"),
                "payout_rail": rec.get("payout_rail", {}).get("code"),
                "fees_summary": rec.get("fees", {}).get("summary"),
                "minimums_summary": rec.get("minimums", {}).get("summary"),
                "kyc_documents_summary": rec.get("kyc_documents", {}).get("summary"),
                "ai_machine_account_posture": rec.get("ai_machine_account_posture", {}).get("code"),
                "ai_machine_account_posture_summary": rec.get("ai_machine_account_posture", {}).get("summary"),
                "official_source_urls": " | ".join(rec.get("official_source_urls", [])),
                "retrieved_at": rec.get("retrieved_at"), "confidence": rec.get("confidence"),
                "record_status": rec.get("record_status"),
                "uncertain_fields": "; ".join(rec.get("uncertain_fields", [])),
                "notes": rec.get("notes"),
            }
            expected["provider_category"] = rec.get("provider_category")
            for col, exp in expected.items():
                if col in row and (row[col] or "") != ("" if exp is None else str(exp)):
                    rep.err(str(csv_path), f"[{row.get('id')}] column '{col}' differs from JSON")
            if "provider_category" in row and row["provider_category"] not in ENUMS["provider_category"]:
                rep.err(str(csv_path), f"[{row.get('id')}] invalid CSV provider_category {row['provider_category']!r}")

    # PII / secret scan over raw file contents
    for p in (json_path, csv_path):
        if Path(p).exists():
            scan_text(rep, str(p), Path(p).read_text(encoding="utf-8"))
    return [i for i in ids if i]


def main(argv):
    rep = Report()
    if argv:
        targets = [(Path(a), Path(a).with_suffix(".csv")) for a in argv]
    else:
        targets = [(PUB_DIR / "platforms.json", PUB_DIR / "platforms.csv")]
    seen = {}
    summary = []
    for jp, cp in targets:
        before = len(rep.errors)
        ids = validate_dataset(jp, cp, rep)
        for i in ids:
            if i in seen and seen[i] != str(jp):
                rep.err(str(jp), f"id '{i}' also present in {seen[i]}")
            seen.setdefault(i, str(jp))
        summary.append((str(jp), len(ids), len(rep.errors) - before))
    site_copy = REPO_ROOT / "site" / "data" / "platforms.json"
    if not argv and site_copy.exists():
        if site_copy.read_bytes() != (PUB_DIR / "platforms.json").read_bytes():
            rep.err(str(site_copy), "site data copy differs from data/platforms.json")
    for path, n, errs in summary:
        print(f"{'OK  ' if errs == 0 else 'FAIL'} {path}: {n} records, {errs} errors")
    for w in rep.warnings:
        print("WARN ", w)
    for e in rep.errors:
        print("ERROR", e)
    total = sum(n for _, n, _ in summary)
    print(f"TOTAL records: {total}; errors: {len(rep.errors)}; warnings: {len(rep.warnings)}")
    return 1 if rep.errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
