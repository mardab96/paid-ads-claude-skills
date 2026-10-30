#!/usr/bin/env python3
"""Two-proportion significance check for experiment-readout-paid-ads.

Inputs are four counts from one declared unique binary outcome per shared
unit. Computes conversion rates, a two-proportion z-test, and its p-value.
The configurable event floors are operational decision gates from the skill;
they are not a power calculation or proof that model assumptions hold.

Usage:
  python3 experiment_significance.py --control-n 2400 --control-conv 96 \
      --variant-n 2350 --variant-conv 122
  (n = clicks, sessions or impressions - same unit both arms)
"""
import argparse, math

def norm_cdf(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--control-n", type=float, required=True)
    ap.add_argument("--control-conv", type=float, required=True)
    ap.add_argument("--variant-n", type=float, required=True)
    ap.add_argument("--variant-conv", type=float, required=True)
    ap.add_argument("--directional-floor", type=float, default=50)
    ap.add_argument("--confident-floor", type=float, default=100)
    a = ap.parse_args()

    values = (a.control_n, a.variant_n, a.control_conv, a.variant_conv)
    if not all(math.isfinite(value) for value in values):
        raise SystemExit("all inputs must be finite")
    if min(a.control_n, a.variant_n) <= 0:
        raise SystemExit("n must be positive for both arms")
    if not 0 <= a.control_conv <= a.control_n:
        raise SystemExit("control-conv must be between 0 and control-n")
    if not 0 <= a.variant_conv <= a.variant_n:
        raise SystemExit("variant-conv must be between 0 and variant-n")
    p1 = a.control_conv / a.control_n
    p2 = a.variant_conv / a.variant_n
    pool = (a.control_conv + a.variant_conv) / (a.control_n + a.variant_n)
    se = math.sqrt(pool * (1 - pool) * (1 / a.control_n + 1 / a.variant_n))
    z = (p2 - p1) / se if se else 0.0
    p_value = 2 * (1 - norm_cdf(abs(z)))
    absolute_difference = p2 - p1
    lift = absolute_difference / p1 if p1 else None
    min_arm = min(a.control_conv, a.variant_conv)

    if min_arm < a.directional_floor:
        event_gate = f"BLOCKED (smallest arm {min_arm:.0f} < {a.directional_floor:.0f} event floor [operational heuristic])"
    elif min_arm < a.confident_floor:
        event_gate = f"directional only ({min_arm:.0f} events in smallest arm) [operational heuristic]"
    else:
        event_gate = f"passes configured event floor ({min_arm:.0f} events in smallest arm) [operational heuristic, not power]"

    print(f"Control:  {a.control_conv:.0f}/{a.control_n:.0f} = {p1*100:.2f}%")
    print(f"Variant:  {a.variant_conv:.0f}/{a.variant_n:.0f} = {p2*100:.2f}%")
    if lift is None:
        effect = f"relative lift: UNDEFINED (control rate is 0); absolute difference: {absolute_difference*100:+.2f} percentage points"
    else:
        effect = f"relative lift: {lift*100:+.1f}%; absolute difference: {absolute_difference*100:+.2f} percentage points"
    p_display = "p < 0.0001" if p_value < 0.0001 else f"p = {p_value:.4f}"
    print(f"{effect} | z = {z:+.2f} | {p_display}")
    print(f"Event gate: {event_gate}")

    if min_arm < a.directional_floor:
        verdict = "rerun bigger or iterate - no winner can be declared at this sample"
    elif p_value < 0.05 and min_arm >= a.confident_floor:
        verdict = (
            "statistically distinguishable on this metric and passes the configured event gate; "
            "this is not a power claim—check unequal exposure, mid-test changes and repeated looks before action"
        )
    elif p_value < 0.05:
        verdict = "directional - significant but marginal sample; treat as a lean, not a winner"
    else:
        verdict = "no significant difference detected at this sample"
    print(f"Verdict: {verdict}")
    print("\nThis is a two-proportion test, not a proof of causal lift, power, or "
          "interval coverage. It assumes one declared binary outcome per shared unit. "
          "The event gate is a local operating policy; the invalidation checklist "
          "(mid-test changes, overlap, unequal flights) and the shallow-vs-deep "
          "rule (qualified rate, ROAS) stay with the skill.")

if __name__ == "__main__":
    main()
