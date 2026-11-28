"""Check evidence-record structure; never claim to verify source truth."""
import argparse
import datetime
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = re.compile(r"(?:arXiv:\d{4}\.\d{4,5}(?:v\d+)?|10\.\d{4,9}/\S+)", re.I)
FIELDS = ("title", "venue_or_status", "version", "relevance", "core_claim",
          "method", "key_results", "author_limitations")
EVIDENCE_FIELDS = ("core_claim", "method", "key_results", "author_limitations")


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def url(value):
    return isinstance(value, str) and urlparse(value).scheme in ("http", "https") and bool(urlparse(value).netloc)


def canonical(identifier):
    return re.sub(r"v\d+$", "", identifier.lower()) if identifier.lower().startswith("arxiv:") else identifier.lower()


def validate(papers, checks, complete=False):
    errors = []
    if not isinstance(papers, list) or not isinstance(checks, list):
        return ["papers.json and spot-checks.json must contain arrays"]
    if complete and not 8 <= len(papers) <= 12:
        errors.append("Complete audit requires 8–12 papers")
    ids = set()
    for i, paper in enumerate(papers):
        prefix = f"paper {i + 1}"
        if not isinstance(paper, dict):
            errors.append(f"{prefix}: must be an object")
            continue
        ident = paper.get("identifier")
        if not isinstance(ident, str) or not IDENTIFIER.fullmatch(ident):
            errors.append(f"{prefix}: invalid DOI/arXiv identifier")
        else:
            key = canonical(ident)
            if key in ids:
                errors.append(f"{prefix}: duplicate identifier")
            ids.add(key)
        for field in FIELDS:
            if not nonempty(paper.get(field)):
                errors.append(f"{prefix}: missing {field}")
        authors = paper.get("authors")
        if not isinstance(authors, list) or not authors or not all(nonempty(a) for a in authors):
            errors.append(f"{prefix}: authors must be a nonempty list of names")
        year = paper.get("year")
        if type(year) is not int or not 2023 <= year <= 2026:
            errors.append(f"{prefix}: year must be 2023–2026")
        if not url(paper.get("source_url")):
            errors.append(f"{prefix}: missing primary-source URL")
        try:
            datetime.date.fromisoformat(paper.get("accessed_on", ""))
        except (ValueError, TypeError):
            errors.append(f"{prefix}: accessed_on must be YYYY-MM-DD")
        evidence = paper.get("evidence", [])
        if not isinstance(evidence, list):
            evidence = []
        for field in EVIDENCE_FIELDS:
            if not any(isinstance(e, dict) and e.get("supports") == field
                       and nonempty(e.get("location")) and nonempty(e.get("quote")) for e in evidence):
                errors.append(f"{prefix}: missing located quotation for {field}")
        status = paper.get("verification_status")
        if status not in ("verified", "unverified", "inaccessible"):
            errors.append(f"{prefix}: invalid verification_status")
        if complete and status != "verified":
            errors.append(f"{prefix}: unresolved source verification")
    if complete and not 2 <= len(checks) <= 3:
        errors.append("Complete audit requires 2–3 spot-checks")
    checked_ids = set()
    for i, check in enumerate(checks):
        prefix = f"spot-check {i + 1}"
        if not isinstance(check, dict):
            errors.append(f"{prefix}: must be an object")
            continue
        ident = check.get("identifier", "")
        key = canonical(ident) if isinstance(ident, str) else ""
        if key not in ids:
            errors.append(f"{prefix}: identifier must refer to an audited paper")
        if key in checked_ids:
            errors.append(f"{prefix}: must check a different paper")
        checked_ids.add(key)
        for field in ("exact_claim", "quote", "explanation"):
            if not nonempty(check.get(field)):
                errors.append(f"{prefix}: missing {field}")
        if check.get("location") not in ("abstract", "introduction"):
            errors.append(f"{prefix}: location must be abstract or introduction")
        if not url(check.get("source_url")):
            errors.append(f"{prefix}: missing source URL")
        if type(check.get("matches")) is not bool:
            errors.append(f"{prefix}: matches must be boolean")
        elif complete and not check["matches"]:
            errors.append(f"{prefix}: unresolved claim mismatch")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--complete", action="store_true", help="require full audit before gap analysis")
    args = parser.parse_args()
    try:
        papers = json.loads((ROOT / "data/papers.json").read_text())
        checks = json.loads((ROOT / "data/spot-checks.json").read_text())
    except (OSError, ValueError) as exc:
        print(f"Cannot read audit records: {exc}", file=sys.stderr)
        return 1
    errors = validate(papers, checks, args.complete)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Structure valid. Source truth still requires manual verification.")
    if not args.complete:
        print("Draft mode: this does NOT authorize gap analysis. Use --complete after the audit.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
