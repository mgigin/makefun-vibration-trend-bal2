# Vibration Trend Classification — BAL2

Entry for the make.fun bounty **u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08** ("Vibration Trend Classification and Onset Estimation").

[![make.fun · u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08?utm_source=github&utm_medium=readme&utm_campaign=u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)
[![Rank](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08/mgigin/makefun-vibration-trend-bal2/rank.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08?utm_source=github&utm_medium=readme&utm_campaign=u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)
[![Reward](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08/mgigin/makefun-vibration-trend-bal2/reward.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08?utm_source=github&utm_medium=readme&utm_campaign=u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)

Compact Python 3 (stdlib only) classifier: one vibration series per test
case, reports the trend label plus the onset time — `sustained_rise`,
`step_stable`, `spike_recovery`, `no_change`, or `insufficient_data`
(rules A / B / C). BAL2 is the slimmed high-accuracy variant: the
second-strongest final-round challenger built in this project
(CORE 79.5/78.4, compressed size 518,147 B with the full MIT LICENSE).

**How it works.** (1) One-line floor removal: readings above
`0.1 * max(v)` count as active (load-bearing for the dev set — without
it the dev score falls to 5/8). (2) Baseline `E` = median of the first
third; ratios `b = v / E`; noise `z` = MAD of the ratios; the departure
threshold adapts as `h = 1 + max(0.14, 3.8 * z)` — a fixed threshold
fails dev case 4, adaptivity is mandatory. (3) Scan with `next()` over
`range(n-1)` plus median-of-8 confirmation (`m(b[i+1:i+9])`), then a
cheap walk-back (capped at 4 steps, no gap condition). (4) Rule C
without the expensive explicit block: a scan reaching into the tail
plus a tail-median band (`2 < m(b[o:]) < 3`) separates a genuine 2–3x
elevated tail from glitches (3.75x) and transients (1.49x); readings
with `n - o < 6` report `insufficient_data` / `no_change`. (5) Spike
guard `max(la, b[-1]) < 1.4` — a true spike's tail returns to baseline,
a negative-return tail stays high. (6) Three-branch classification:
spike when `max(p) > 2 * la - 1`, rise when `la / m(p[:q]) > h`,
otherwise step when `la > 1.12`; onset is the midpoint
`(t[j-1] + t[j]) / 2`.

**How it runs.** `python3 main.py` — the harness sets
`MAKEFUN_INPUT_DIR` (default `/input`) and `MAKEFUN_OUTPUT_DIR`
(default `/output`); for every `<id>.in` it writes `<id>.out`, a single
JSON line `{"label": ..., "onset_time": ...}`. Runs in ~0.1 s for the
8 dev cases. Deterministic: two runs write identical bytes.

**Verification.** 8/8 dev examples pass the reference checker;
synthetic suites: CORE 79.5% / 78.4% (342/430, 337/430 over seeds 0/1),
STRESS 44.6% / 45.6%, suite2 60.8% (368/605) — measured with the kit
harness and the reference checker, independently re-verified before
submission.
