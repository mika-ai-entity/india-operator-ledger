#!/usr/bin/env python3
"""Customer-facing checks for the generated site under site/.

Fails (exit 1) if:
  * any HTML page shows a raw Markdown table separator such as "| --- |" or "|---|",
    or leftover Markdown emphasis ("*word*") in visible text;
  * a public page says the site or repository has not been published / is not yet published,
    or that GitHub Pages has not been enabled;
  * a platform record labelled as a direct INR bank payout has a payout currency other than
    INR, or the comparison table / platform page labels a record "Direct INR bank payout"
    while its recorded currency is not INR;
  * site/methodology.html or site/licence-plan.html is out of date with its Markdown source.

Standard library only. Run: python3 scripts/check_site.py
"""
import html
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
errors = []

MD_TABLE_SEP = re.compile(r"\|\s*:?-{3,}:?\s*\|")
MD_EMPHASIS = re.compile(r"(?<![\w*])\*(?!\s)[^*<>\n]{1,80}?(?<!\s)\*(?![\w*])")
STALE = re.compile(
    r"(has|have|had)\s+(still\s+)?not\s+(yet\s+)?been\s+(published|pushed|released)"
    r"|not\s+yet\s+(been\s+)?(published|pushed|released|public)"
    r"|still\s+not\s+(been\s+)?(published|pushed|released)"
    r"|unpublished\s+tree"
    r"|GitHub\s+Pages\s+(has\s+not|was\s+not)\s+(been\s+)?enabled"
    r"|this\s+tree\s+has\s+(still\s+)?not",
    re.I)


def visible_text(src):
    src = re.sub(r"<(script|style)\b.*?</\1>", " ", src, flags=re.S | re.I)
    src = re.sub(r"<[^>]+>", "", src)
    return html.unescape(src)


def check_html():
    pages = sorted(SITE.rglob("*.html"))
    for p in pages:
        rel = p.relative_to(ROOT).as_posix()
        src = p.read_text(encoding="utf-8")
        text = visible_text(src)
        for m in MD_TABLE_SEP.finditer(text):
            errors.append(f"{rel}: raw Markdown table separator rendered as text: {m.group(0)!r}")
        for line in text.splitlines():
            if line.strip().startswith("|") and line.strip().endswith("|") and line.count("|") >= 3:
                errors.append(f"{rel}: raw Markdown table row rendered as text: {line.strip()[:80]!r}")
        for m in MD_EMPHASIS.finditer(text):
            errors.append(f"{rel}: unrendered Markdown emphasis: {m.group(0)!r}")
        for m in STALE.finditer(text):
            errors.append(f"{rel}: stale pre-publication wording: {m.group(0)!r}")
    return len(pages)


def check_payout_labels():
    doc = json.loads((ROOT / "data" / "platforms.json").read_text(encoding="utf-8"))
    recs = {r["id"]: r for r in doc["platforms"]}
    for pid, r in recs.items():
        sup = r["india_payout_support"]["code"]
        cur = r["payout_currency"]["code"]
        if sup == "yes_direct_inr_bank" and cur == "USD":
            errors.append(f"data/platforms.json [{pid}]: labelled direct INR bank payout but payout currency is USD")
        if sup == "yes_india_bank_payout" and cur == "INR":
            errors.append(f"data/platforms.json [{pid}]: currency is INR but payout support is not coded as direct INR")
    # CSV parity for the payout code
    import csv
    with open(ROOT / "data" / "platforms.csv", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            r = recs.get(row["id"])
            if r and row["india_payout_support"] != r["india_payout_support"]["code"]:
                errors.append(f"data/platforms.csv [{row['id']}]: payout code differs from JSON")
    # Comparison table labels
    idx = (SITE / "index.html").read_text(encoding="utf-8")
    for m in re.finditer(r'<tr data-platform="([^"]+)"[^>]*>(.*?)</tr>', idx, flags=re.S):
        pid, row = m.group(1), visible_text(m.group(2))
        r = recs.get(pid)
        if not r:
            continue
        if "Direct INR bank payout" in row and r["india_payout_support"]["code"] != "yes_direct_inr_bank":
            errors.append(f"site/index.html [{pid}]: shows 'Direct INR bank payout' but payout support is {r['india_payout_support']['code']}")
        if "Direct INR bank payout" in row and r["payout_currency"]["code"] == "USD":
            errors.append(f"site/index.html [{pid}]: shows 'Direct INR bank payout' but recorded currency is USD")
    # Platform pages
    for pid, r in recs.items():
        page = SITE / "platforms" / f"{pid}.html"
        if not page.exists():
            errors.append(f"missing platform page for {pid}")
            continue
        text = visible_text(page.read_text(encoding="utf-8"))
        m = re.search(r"India payout support.*?Recorded as:\s*([^\n]+)", text, flags=re.S)
        if m and m.group(1).strip().startswith("Direct INR bank payout") and r["india_payout_support"]["code"] != "yes_direct_inr_bank":
            errors.append(f"site/platforms/{pid}.html: says 'Direct INR bank payout' but payout support is {r['india_payout_support']['code']}")
        if "yes_direct_inr_bank" in text and r["india_payout_support"]["code"] != "yes_direct_inr_bank":
            errors.append(f"site/platforms/{pid}.html: shows code yes_direct_inr_bank but record is {r['india_payout_support']['code']}")


def check_rendered_docs():
    res = subprocess.run([sys.executable, str(ROOT / "scripts" / "render_doc_pages.py"), "--check"],
                         capture_output=True, text=True)
    if res.returncode != 0:
        errors.append("doc pages out of date with Markdown sources: " + res.stdout.strip().replace("\n", "; "))


def main():
    n = check_html()
    check_payout_labels()
    check_rendered_docs()
    for e in errors:
        print("ERROR", e)
    print(f"SITE CHECK {'FAIL' if errors else 'OK'}: {n} HTML pages scanned; {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
