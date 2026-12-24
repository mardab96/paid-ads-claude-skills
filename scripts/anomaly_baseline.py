#!/usr/bin/env python3
"""Anomaly baseline calculator for performance-anomaly-explainer-paid-ads.

Input: daily CSV with a date column and metric columns (spend, clicks,
conversions at minimum). Computes the trailing-baseline mean and standard
deviation (same-weekday by default), the deviation of the anomaly period, the
volume floor check, and the verdict tier from the skill's Decision rules:
within normal variance / investigate / significant.

Usage:
  python3 anomaly_baseline.py daily.csv --anomaly-days 1
  python3 anomaly_baseline.py daily.csv --anomaly-days 3 --baseline-days 28 --no-weekday

Exit codes: 0 ok, 2 could not read input.
"""
import argparse, csv, math, re, sys
from datetime import datetime

TOTAL_LABELS = {"total", "totals", "grand total", "account total", "all campaigns"}

def is_total_row(row, name_col=None):
    """True for an export's own totals line, such as "Total: Campaigns".
    Counting it next to the rows it sums would double every figure."""
    for cell in (next(iter(row.values()), ""), row.get(name_col)):
        label = str(cell or "").strip().casefold()
        if label in TOTAL_LABELS or label.startswith(("total:", "total of ")):
            print(f"NOTE: totals row left out: {cell}", file=sys.stderr)
            return True
    return False

def num(v, whole=False):
    v = str(v or "").replace("$", "").replace("%", "").strip()
    # 1.234,56 and 12,50 use a decimal comma; dropping it would change the amount.
    if re.search(r"\..*,|,(?!\d{3}(?!\d))[^,]*$", v):
        return None
    if whole and re.fullmatch(r"[1-9]\d{0,2}(\.\d{3})+", v):
        return None  # 1.234 clicks means 1234, not one and a bit
    try:
        value = float(v.replace(",", ""))
    except ValueError:
        return None
    return value if math.isfinite(value) else None

def parse_date(s):
    raw = str(s).strip()[:10]
    if "/" in raw:
        raise ValueError(
            f"ambiguous slash date {raw!r}; re-export dates as YYYY-MM-DD"
        )
    for fmt in ("%Y-%m-%d", "%Y/%m/%d"):
        try:
            return datetime.strptime(raw, fmt)
        except ValueError:
            continue
    return None

def pick(header, cands):
    for h in header:
        if any(c in h.strip().lower() for c in cands):
            return h
    return None

def stats(vals):
    n = len(vals)
    if n < 2:
        return None, None
    m = sum(vals) / n
    sd = math.sqrt(sum((v - m) ** 2 for v in vals) / (n - 1))
    return m, sd

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csvfile")
    ap.add_argument("--anomaly-days", type=int, default=1)
    ap.add_argument("--baseline-days", type=int, default=28)
    ap.add_argument("--no-weekday", action="store_true",
                    help="use all baseline days, not same-weekday")
    ap.add_argument("--min-clicks", type=float, default=50)
    ap.add_argument("--min-conv", type=float, default=10)
    a = ap.parse_args()

    try:
        with open(a.csvfile, newline="", encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f))
    except OSError as e:
        print(f"READ FAILED (not the same as a quiet account): {e}", file=sys.stderr)
        sys.exit(2)
    if not rows:
        print("CSV read fine but has zero rows - a finding about the export, not the account.")
        return

    header = list(rows[0].keys())
    c_date = pick(header, ["date", "day"])
    if not c_date:
        sys.exit(f"no date column found. Header: {header}")
    metric_cols = {}
    for key, cands in [("spend", ["spend", "amount spent", "cost"]),
                       ("clicks", ["clicks"]),
                       ("conversions", ["conversions", "results", "purchases", "leads"])]:
        col = pick(header, cands)
        if col:
            metric_cols[key] = col
    missing_metrics = {"spend", "clicks", "conversions"} - set(metric_cols)
    if missing_metrics:
        sys.exit(
            "missing required metric column(s): " + ", ".join(sorted(missing_metrics))
        )

    c_name = pick(header, ["campaign", "ad set", "ad group", "name"])
    daily = {}
    for row_number, r in enumerate(rows, start=2):
        if is_total_row(r, c_name):
            continue
        try:
            d = parse_date(r[c_date])
        except ValueError as exc:
            sys.exit(f"row {row_number}: {exc}")
        if not d:
            sys.exit(f"row {row_number}: invalid date {r[c_date]!r}")
        day = daily.setdefault(d.date(), {})
        for key, col in metric_cols.items():
            value = num(r.get(col), whole=key == "clicks")
            if value is None:
                sys.exit(
                    f"row {row_number}: {key} is blank or non-numeric; "
                    "not read as zero"
                )
            day[key] = day.get(key, 0.0) + value
    days = sorted(daily)
    if len(days) < a.anomaly_days + 7:
        print(f"Only {len(days)} days of data - too short for a {a.baseline_days}d baseline. "
              "Verdict: needs_data.")
        return

    anom_days = days[-a.anomaly_days:]
    base_days = [d for d in days[:-a.anomaly_days] if (days[-1] - d).days <= a.baseline_days + a.anomaly_days]
    if not a.no_weekday and a.anomaly_days == 1:
        wd = anom_days[0].weekday()
        wd_base = [d for d in base_days if d.weekday() == wd]
        if len(wd_base) >= 3:
            base_days = wd_base
            base_label = f"same-weekday ({len(base_days)} days)"
        else:
            base_label = f"all days (only {len(wd_base)} same-weekday points)"
    else:
        base_label = f"all days ({len(base_days)})"

    anom_clicks = sum(daily[d].get("clicks", 0) for d in anom_days)
    anom_conv = sum(daily[d].get("conversions", 0) for d in anom_days)
    volume_ok = anom_clicks >= a.min_clicks or anom_conv >= a.min_conv

    derived = ["spend", "clicks", "conversions"]
    if "spend" in metric_cols and "conversions" in metric_cols:
        derived.append("CPA")
    print(f"Baseline: {base_label}, window {a.baseline_days}d. Anomaly period: "
          f"{anom_days[0]}..{anom_days[-1]} ({anom_clicks:.0f} clicks, {anom_conv:.0f} conv). "
          f"Volume floor {'met' if volume_ok else 'NOT met'} "
          f"(need {a.min_clicks:.0f} clicks or {a.min_conv:.0f} conv) [heuristic]\n")
    print("| Metric | Baseline mean | SD | Anomaly value | Z | Verdict |")
    print("|---|---:|---:|---:|---:|---|")
    for m in derived:
        def val(d):
            day = daily[d]
            if m == "CPA":
                return day.get("spend", 0) / day["conversions"] if day.get("conversions") else None
            return day.get(m, 0.0)
        base_vals = [v for v in (val(d) for d in base_days) if v is not None]
        anom_vals = [v for v in (val(d) for d in anom_days) if v is not None]
        if m == "CPA" and anom_conv < 5 * a.anomaly_days:
            print(f"| CPA | - | - | - | - | unreadable daily below ~5 conv/day; judge weekly [heuristic] |")
            continue
        mean, sd = stats(base_vals)
        if mean is None or not anom_vals:
            print(f"| {m} | - | - | - | - | insufficient baseline |")
            continue
        av = sum(anom_vals) / len(anom_vals)
        tol = 1e-9 * max(1.0, abs(mean))
        if sd <= tol:
            if abs(av - mean) <= tol:
                z_text = "0.0"
                verdict = "unchanged from constant baseline - monitor"
            else:
                z_text = "undefined (SD 0)"
                verdict = (
                    "changed from constant baseline - at least investigate; "
                    "judge size and change log, not Z"
                )
        else:
            z = (av - mean) / sd
            z_text = f"{z:+.1f}"
            if not volume_ok:
                verdict = "monitor (volume floor not met)"
            elif abs(z) < 2:
                verdict = "within normal variance - monitor"
            elif abs(z) < 3:
                verdict = "investigate"
            else:
                verdict = "significant"
        if not volume_ok and sd > tol:
            verdict = "monitor (volume floor not met)"
        print(f"| {m} | {mean:,.2f} | {sd:,.2f} | {av:,.2f} | {z_text} | {verdict} |")
    print("\nTracking changes outrank statistics: a logged tracking or site change in "
          "the window makes the verdict 'significant' regardless of Z. Attribution "
          "order and the change-log check stay with the skill.")

if __name__ == "__main__":
    main()
