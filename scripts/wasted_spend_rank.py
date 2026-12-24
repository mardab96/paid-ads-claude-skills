#!/usr/bin/env python3
"""Wasted-spend ranker for wasted-spend-finder-paid-ads.

Applies the skill's Decision rules deterministically to a segment-level CSV:
waste candidate (spend >= 2x target CPA, zero conversions, window closed),
expected-conversions test (clicks x baseline CVR), weak segment, needs_data.
Totals reclaimable spend by confidence tier so the headline number is
reproducible instead of narrated.

Input CSV columns (auto-detected): segment name, spend, clicks, conversions.
Optional column `window_closed` (yes/no) - without it, pass --assume-closed
explicitly or every zero-conversion segment stays needs_data.

Usage:
  python3 wasted_spend_rank.py segments.csv --target-cpa 60 --baseline-cvr 0.02 --assume-closed

Exit codes: 0 ok, 2 could not read input.
"""
import argparse, csv, math, re, sys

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
    ap.add_argument("--baseline-cvr", type=float, required=True,
                    help="account baseline CVR as a fraction, e.g. 0.02")
    ap.add_argument("--waste-multiple", type=float, default=2.0,
                    help="spend >= N x target CPA with 0 conv = waste [heuristic]")
    ap.add_argument("--assume-closed", action="store_true",
                    help="treat all rows as past the conversion window")
    a = ap.parse_args()

    try:
        with open(a.csvfile, newline="", encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f))
    except OSError as e:
        print(f"READ FAILED (not the same as a clean account): {e}", file=sys.stderr)
        sys.exit(2)
    if not rows:
        print("CSV read fine but has zero rows - a finding about the export, not the account.")
        return

    header = list(rows[0].keys())
    c_name = pick(header, ["segment", "term", "placement", "audience", "campaign", "name"])
    c_spend = pick(header, ["spend", "cost", "amount"])
    c_clicks = pick(header, ["clicks"])
    c_conv = pick(header, ["conversions", "results", "leads", "purchases"])
    c_closed = pick(header, ["window_closed", "closed"])
    if not c_name or not c_spend or not c_clicks or not c_conv:
        sys.exit(
            "could not detect segment, spend, clicks and conversions columns. "
            f"Header: {header}"
        )
    if not 0 <= a.baseline_cvr <= 1:
        sys.exit("--baseline-cvr must be a fraction from 0 through 1 (e.g. 0.02)")

    tiers = {"high": 0.0, "medium": 0.0}
    print(f"Rules: waste = spend >= {a.waste_multiple:.1f}x target CPA ({a.waste_multiple*a.target_cpa:.0f}) "
          f"with 0 conversions after the window; expected conversions = clicks x "
          f"baseline CVR {a.baseline_cvr*100:.1f}%; >= 3 expected with 0 actual = waste "
          f"[heuristics from the skill]\n")
    print("| Segment | Spend | Clicks | Conv | Expected conv | Class | Confidence |")
    print("|---|---:|---:|---:|---:|---|---|")
    parsed_rows = []
    for row_number, row in enumerate(rows, start=2):
        if is_total_row(row, c_name):
            continue
        name = row[c_name].strip()
        spend, clicks, conv = num(row.get(c_spend)), num(row.get(c_clicks), whole=True), num(row.get(c_conv))
        if not name or spend is None or clicks is None or conv is None:
            sys.exit(
                f"row {row_number}: segment, spend, clicks or conversions is blank/invalid; "
                "not read as zero"
            )
        parsed_rows.append((name, spend, clicks, conv, row))
    for name, spend, clicks, conv, r in sorted(parsed_rows, key=lambda row: -row[1]):
        closed = a.assume_closed or (c_closed and str(r.get(c_closed, "")).strip().lower() in ("yes", "true", "1"))
        expected = clicks * a.baseline_cvr
        if conv == 0:
            if not closed:
                cls, conf = "needs_data (window open)", "-"
            elif spend >= a.waste_multiple * a.target_cpa and expected >= 3:
                cls, conf = "waste candidate", "high"
                tiers["high"] += spend
            elif spend >= a.waste_multiple * a.target_cpa:
                # skill rule: expected < 3 conversions -> needs_data, not waste
                cls, conf = "needs_data (thin click base)", "-"
            else:
                cls, conf = "needs_data (below spend floor)", "-"
        elif conv >= 5 and spend / conv > 2 * a.target_cpa:
            cls, conf = "weak segment - deep-dive before cutting", "medium"
            tiers["medium"] += spend
        else:
            cls, conf = "not waste at these rules", "-"
        print(f"| {name} | {spend:,.0f} | {clicks:,.0f} | {conv:,.0f} | {expected:,.1f} | {cls} | {conf} |")
    print(f"\nReclaimable (high confidence): {tiers['high']:,.0f}")
    print(f"Reclaimable (medium confidence, report separately): {tiers['medium']:,.0f}")
    print("Never present the combined number as savings. Tracking-gap segments "
          "must be resolved by the signal audit before any cut.")

if __name__ == "__main__":
    main()
