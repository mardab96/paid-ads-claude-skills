#!/usr/bin/env python3
"""Two-proportion significance check for experiment-readout-paid-ads.

Inputs are the four numbers of an A/B ads test. Computes conversion rates,
a two-proportion z-test, the p-value, and the sample-adequacy verdict from
the skill's Decision rules (~50 conversions per arm directional, ~100
confident). Enforces "do not declare a winner from weak sample size" with
math instead of vibes.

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

    if min(a.control_n, a.variant_n) <= 0:
        raise SystemExit("n must be positive for both arms")
    p1 = a.control_conv / a.control_n
    p2 = a.variant_conv / a.variant_n
    pool = (a.control_conv + a.variant_conv) / (a.control_n + a.variant_n)
    se = math.sqrt(pool * (1 - pool) * (1 / a.control_n + 1 / a.variant_n))
    z = (p2 - p1) / se if se else 0.0
    p_value = 2 * (1 - norm_cdf(abs(z)))
    lift = (p2 - p1) / p1 if p1 else float("inf")
    min_arm = min(a.control_conv, a.variant_conv)

    if min_arm < a.directional_floor:
        adequacy = f"INADEQUATE (smallest arm {min_arm:.0f} < {a.directional_floor:.0f} floor [heuristic])"
    elif min_arm < a.confident_floor:
        adequacy = f"directional only ({min_arm:.0f} conv in smallest arm) [heuristic]"
    else:
        adequacy = "adequate"

    print(f"Control:  {a.control_conv:.0f}/{a.control_n:.0f} = {p1*100:.2f}%")
    print(f"Variant:  {a.variant_conv:.0f}/{a.variant_n:.0f} = {p2*100:.2f}%")
    print(f"Lift: {lift*100:+.1f}% | z = {z:+.2f} | p = {p_value:.4f}")
    print(f"Sample adequacy: {adequacy}")

    if min_arm < a.directional_floor:
        verdict = "rerun bigger or iterate - no winner can be declared at this sample"
    elif p_value < 0.05 and min_arm >= a.confident_floor:
        verdict = "statistically significant at adequate sample - a real difference on THIS metric"
    elif p_value < 0.05:
        verdict = "directional - significant but marginal sample; treat as a lean, not a winner"
    else:
        verdict = "no significant difference detected at this sample"
    print(f"Verdict: {verdict}")
    print("\nThis settles only the shallow metric. The invalidation checklist "
          "(mid-test changes, overlap, unequal flights) and the shallow-vs-deep "
          "rule (qualified rate, ROAS) stay with the skill.")

if __name__ == "__main__":
    main()
