# Problem 3 – Adversarial Market-Making Agent

**Candidate Name:** Deeksha Mishra
**Institution & Roll Identifier:** VIT Bhopal University | <ROLL NUMBER>
**GitHub Repository Link:** <REPO URL>
**Target Commit Hash:** <SHA>

## 1. Problem Definition
Quote continuously, earn the spread from uninformed flow, avoid being the stale quote informed traders pick off (adverse selection), and bound inventory. Toxic flow is one-sided, clustered and precedes price moves; the agent must not over-react to look-alike flow (momentum ignition).

## 2. Solution Approach
1. Read lagged reference price, tape, own fills, inventory.
2. Learn how well signed flow predicts the reference's next move; protect the exposed side.
3. Quote an Avellaneda–Stoikov (A-S) spread around an inventory-skewed price; widen on toxicity, jumps and learned per-side markout losses.
4. Pull or shrink quotes under extreme toxicity; reduce-only past the soft inventory cap or after a drawdown.
5. A venue-side gateway sanitises every quote regardless of agent logic.

Trade-off: protecting only the exposed side (not shifting both quotes) resists ignition traps (ablation `shift-mode`: -2% to -55% PnL). Flow-awareness costs ~1–2% PnL in-distribution but buys lower drawdown and robustness under shift.

## 3. User Interface
CLI: `make run` prints Markdown tables, saved to `results/`.

## 4. System Architecture
**Venue model.** Uninformed arrivals: intensity A·e^(−kδ). Informed traders see fair value `horizon` steps ahead and trade only when a quote is stale. Agents see only a lagged, noisy reference.
**Quoting.** Reservation price r = ref − γσ²τq; half-spread = ½γσ²τ + (1/γ)ln(1+γ/k). σ is a jump-winsorised EWMA of |Δref|.
**Flow signal.** Online regression through the origin with forgetting, β = Sxy/(Sxx+ridge), predicting the reference's 12-step move from decayed signed flow.
**Toxicity.** VPIN over volume buckets, z-scored against a slow baseline; widening above z=3, side pull at z>6 with hysteresis, size shrink.
**Markout feedback.** Each fill is marked 12 steps later; per-side EWMA widens the side being picked off.
Pure standard-library Python, O(1) per tick; integer ticks and lots make accounting exact.

## 5. Invariants & Edge Conditions
Enforced by the gateway, checked by 33 tests:
- |inventory| ≤ 50 always, even against a hostile agent.
- Integer on-tick prices, bounded sizes, ±25-tick band, no self-cross.
- Cash and inventory exactly reproducible from the fill log; PnL = cash + inv·fv.
- No overfills; agent exceptions, NaN, negative or wrong-type output are isolated.
- Determinism, common random numbers, 0/1/2-step episodes, kill-switch, NaN data guard.

## 6. Empirical Benchmarks
**Setup.** Synthetic venue, 10,000 steps/episode, 20 held-out seeds (1000–1019); tuning used seeds 0–5 only. "Shifted" = out-of-distribution: σ×1.4, k×0.7, A×0.7, ref lag 6, informed horizon 16, ref noise 0.5, informed rate ×1.3. Solo = each agent alone on identical flow; arena = all agents share one book. PnL in tick·lots.

| Regime (solo) | Adaptive PnL | A-S PnL | Adaptive max DD | A-S max DD |
|---|---|---|---|---|
| calm | 10,332 | 10,509 | 12 | 27 |
| toxic | 9,427 | 9,577 | 32 | 69 |
| jumpy | 9,169 | 7,232 | 66 | 236 |
| ignition | 10,905 | 11,098 | 21 | 43 |
| mixed | 9,899 | 9,849 | 30 | 83 |
| shifted toxic | 4,553 | 3,659 | 47 | 114 |
| shifted jumpy | 4,359 | 1,630 | 80 | 484 |
| shifted mixed | 4,689 | 3,887 | 43 | 121 |

Reading: in-distribution, PnL is statistically tied with A-S (95% CIs overlap) except jumpy (+27%); the clear gain is 2–4× lower drawdown. Under shift Adaptive wins on PnL in all five regimes. In the shifted arena A-S loses money in toxic (-179) and jumpy (-728) while Adaptive stays positive (+116, +198). Decision latency in CPython: p50 7 µs, p99 24 µs.
**Ablations.** Flow protection matters most under shift (up to -12% PnL without it). VPIN toxicity adds up to ~4% under shift and is slightly negative in-distribution; markout feedback ≈0; the kill-switch never fired in benchmarks (unit-tested only).

## 7. Trade-Offs & Scalability
Limits: synthetic simulator (no real queue dynamics, fees, latency, multi-level book); k fixed, not estimated online; single instrument. At 10× throughput the Python loop is the bottleneck; remedy: Rust/C++ quote path, batched estimator updates, requote only on ≥1-tick moves.

## 8. AI Assistance Audit Log
**Tools:** Claude (Sonnet 5.5) via Claude Code drafted code, tests and this report; I reviewed it.
**Flaws found and fixed:**
1. *Benign adversary.* Informed flow rarely exceeded the half-spread, so even a fixed-spread maker profited and defences had nothing to defend. Diagnosis: positive markout for every agent. Fix: conviction-scaled informed arrivals and a longer horizon.
2. *Shift-both-quotes adjustment* fell into the ignition trap (max inventory 43 vs 12 for A-S). Fix: widen only the exposed side.
3. *Vacuous audit.* Generated check `size - left > size` can never be true; replaced with `left < 0`.
