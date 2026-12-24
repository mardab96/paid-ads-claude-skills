#!/usr/bin/env python3
"""N-gram search-term aggregator for search-terms-intent-hygiene-paid-ads.

Aggregates a Google Ads search terms CSV into 1/2/3-gram clusters with summed
cost, clicks and conversions, and ranks negative-keyword candidates by wasted
cost per n-gram - the one task in the pack that is painful by hand and
trivially deterministic. Applies the skill's cluster floor (20+ clicks or
2x target CPA with zero conversions) [heuristic].

Usage:
  python3 ngram_terms.py search_terms.csv --target-cpa 60
  python3 ngram_terms.py search_terms.csv --target-cpa 60 --top 25 --min-n 1 --max-n 3

Exit codes: 0 ok, 2 could not read input.
"""
import argparse, csv, math, re, sys
from collections import defaultdict

TOTAL_LABELS = {"total", "totals", "grand total", "account total", "all campaigns"}

def is_total_row(row, name_col=None):
    """True for an export's own totals line, such as "Total: Search terms".
    Counting it next to the rows it sums would double every figure."""
    for cell in (next(iter(row.values()), ""), row.get(name_col)):
        label = str(cell or "").strip().casefold()
        if label in TOTAL_LABELS or label.startswith(("total:", "total of ")):
            print(f"NOTE: totals row left out: {cell}", file=sys.stderr)
            return True
    return False

def num(v, whole=False):
    text = str(v or "").replace("$", "").replace("%", "").strip()
    if not text:
        return None
    # Drop spaces and a currency mark at either end. Any other mark stays, so
    # the cell is refused instead of read as a different number.
    text = re.sub(r"^(?:[^\W\d_]+\.|[^\d.,()\-−])+|[^\d.,()\-−]+\.?$|[\s'’]", "", text)
    if whole and re.fullmatch(r"[1-9]\d{0,2}(\.\d{3})+", text):
        return None  # 1.234 clicks means 1234, not one and a bit
    if "," in text and "." in text:
        text = text.replace(",", "") if text.rfind(".") > text.rfind(",") else text.replace(".", "").replace(",", ".")
    elif "," in text:
        text = text.replace(",", ".") if len(text.rsplit(",", 1)[1]) <= 2 else text.replace(",", "")
    try:
        value = float(text)
    except ValueError:
        return None
    return value if math.isfinite(value) and value >= 0 else None

def pick(header, cands):
    for h in header:
        if any(c in h.strip().lower() for c in cands):
            return h
    return None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csvfile")
    ap.add_argument("--target-cpa", type=float, required=True)
    ap.add_argument("--min-n", type=int, default=1)
    ap.add_argument("--max-n", type=int, default=3)
    ap.add_argument("--top", type=int, default=30)
    ap.add_argument("--cluster-clicks", type=float, default=20,
                    help="cluster negation floor: clicks [heuristic]")
    a = ap.parse_args()

    try:
        with open(a.csvfile, newline="", encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f))
    except OSError as e:
        print(f"READ FAILED (not the same as a clean search-terms report): {e}", file=sys.stderr)
        sys.exit(2)
    if not rows:
        print("CSV read fine but has zero rows - a finding about the export, not the account.")
        return

    header = list(rows[0].keys())
    c_term = pick(header, ["search term", "search_term", "query", "term"])
    c_cost = pick(header, ["cost", "spend"])
    c_clicks = pick(header, ["clicks"])
    c_conv = pick(header, ["conversions", "conv"])
    if not c_term or not c_cost or not c_clicks or not c_conv:
        sys.exit(
            "could not detect term, cost, clicks and conversions columns. "
            f"Header: {header}"
        )

    grams = defaultdict(lambda: {"cost": 0.0, "clicks": 0.0, "conv": 0.0, "terms": 0})
    for row_number, r in enumerate(rows, start=2):
        if is_total_row(r, c_term):
            continue
        term = str(r[c_term]).lower().strip()
        toks = [t for t in term.split() if t]
        cost, clicks, conv = num(r.get(c_cost)), num(r.get(c_clicks), whole=True), num(r.get(c_conv))
        if not toks:
            continue
        if cost is None or clicks is None or conv is None:
            sys.exit(
                f"row {row_number}: cost, clicks or conversions is blank/invalid; "
                "not read as zero"
            )
        seen = set()
        for n in range(a.min_n, a.max_n + 1):
            for i in range(len(toks) - n + 1):
                g = " ".join(toks[i:i + n])
                if g in seen:
                    continue
                seen.add(g)
                d = grams[g]
                d["cost"] += cost; d["clicks"] += clicks
                d["conv"] += conv; d["terms"] += 1

    cands = []
    for g, d in grams.items():
        if d["conv"] > 0 or d["terms"] < 2:
            continue
        meets = d["clicks"] >= a.cluster_clicks or d["cost"] >= 2 * a.target_cpa
        cands.append((g, d, meets))
    cands.sort(key=lambda x: -x[1]["cost"])

    print(
        "Zero-conversion n-gram clusters, ranked by candidate cost. Cluster negation "
        f"floor: {a.cluster_clicks:.0f}+ clicks or {2*a.target_cpa:.0f} cost "
        f"[heuristic]. {len(rows)} terms scanned.\n"
    )
    print("| N-gram | Terms | Cost | Clicks | Meets negation floor |")
    print("|---|---:|---:|---:|---|")
    for g, d, meets in cands[:a.top]:
        print(f"| {g} | {d['terms']} | {d['cost']:,.0f} | {d['clicks']:,.0f} | {'YES - negative candidate' if meets else 'no - watch'} |")
    print("\nIntent classification, match-type choice and placement level stay with "
          "the skill: a high-cost n-gram can still be a good query (brand, long "
          "sales cycle). This table finds the candidates; it does not negate.")

if __name__ == "__main__":
    main()
