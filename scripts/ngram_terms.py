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
import argparse, csv, sys
from collections import defaultdict

def num(v):
    v = str(v or "").replace(",", "").replace("$", "").replace("%", "").strip()
    try:
        return float(v)
    except ValueError:
        return 0.0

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
    if not c_term or not c_cost:
        sys.exit(f"could not detect term/cost columns. Header: {header}")

    grams = defaultdict(lambda: {"cost": 0.0, "clicks": 0.0, "conv": 0.0, "terms": 0})
    for r in rows:
        term = str(r[c_term]).lower().strip()
        toks = [t for t in term.split() if t]
        cost, clicks = num(r.get(c_cost)), num(r.get(c_clicks)) if c_clicks else 0.0
        conv = num(r.get(c_conv)) if c_conv else 0.0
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

    print(f"Zero-conversion n-gram clusters, ranked by wasted cost. Cluster negation "
          f"floor: {a.cluster_clicks:.0f}+ clicks or {2*a.target_cpa:.0f} cost [heuristic]. "
          f"{len(rows)} terms scanned.\n")
    print("| N-gram | Terms | Cost | Clicks | Meets negation floor |")
    print("|---|---:|---:|---:|---|")
    for g, d, meets in cands[:a.top]:
        print(f"| {g} | {d['terms']} | {d['cost']:,.0f} | {d['clicks']:,.0f} | {'YES - negative candidate' if meets else 'no - watch'} |")
    print("\nIntent classification, match-type choice and placement level stay with "
          "the skill: a high-cost n-gram can still be a good query (brand, long "
          "sales cycle). This table finds the candidates; it does not negate.")

if __name__ == "__main__":
    main()
