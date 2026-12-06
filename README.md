# Adversarial Market-Making Agent (Yubi Challenge – Problem 3)

An automated market maker that quotes a two-sided book, stays profitable, and defends
itself against adverse selection and toxic order flow. The repo contains

* `src/mm/agents/adaptive.py` – the agent (`AdaptiveMM`)
* `src/mm/agents/baselines.py` – opponents: `Naive`, `AS` (Avellaneda–Stoikov), `Penny`
* `src/mm/sim.py` – limit-order-book venue with informed, toxic and "ignition" flow
* `src/mm/gateway.py` – independent pre-trade risk gateway
* `src/mm/estimators.py` – EWMA, online regression, VPIN
* `src/mm/bench.py` – benchmark CLI; `tests/` – invariant and behaviour tests

## Run (one command, < 1 minute)

```bash
make run            # tests, then sample benchmark on held-out seeds
# or
docker build -t mm . && docker run --rm mm
```

`make bench` runs the full evaluation (20 held-out seeds × 5 regimes × in-distribution /
shifted × solo / head-to-head arena, plus ablations; a few minutes). Results are written to
`results/benchmark_*.md|json`. Only the Python standard library is needed to run the agent;
`requirements.txt` pins pytest and its transitive dependencies.

## Execution flow

```
for each step t:
  Observation(ref price [lagged+noisy], BBO, tape, own fills, inventory, cash)
        │
        ▼
  AdaptiveMM.quote()                       Venue
   1 ingest: tape → flow, VPIN; fills →    2 Gateway.sanitize (ticks, size, position
     markouts; ref → sigma, jump flag         room, band, no self-cross)
   2 kill-switch / data guard              3 flow arrives: noise, informed, ignition
   3 reservation price, A-S spread         4 price-time priority matching vs all
   4 widen: VPIN z, per-side markout,        agents + background book
     jump cool-down, flow protection       5 fills & tape queued for next step
   5 pull exposed side, size shrink,
     position caps
```

## Agent interface

```python
class MyAgent(MarketMaker):
    def quote(self, obs: Observation) -> Quote: ...   # Quote(bid_px, bid_sz, ask_px, ask_sz), int ticks/lots
```

Any agent can be dropped into `Simulator.run({"name": agent, ...})` and competes
head-to-head with the others for fills.

## Tests

`make test` – 33 tests: position limit never breached (including a hostile agent that
sends crossed, NaN, negative, oversized, wrong-type quotes and raises exceptions), exact
integer accounting (`cash`/`inventory` reproducible from the fill log, PnL = cash + inv·fv),
no overfills, determinism and common random numbers, gateway fuzzing, kill-switch,
bad-data guard, estimators.

See `SUBMISSION.md` for the formulation, benchmarks and limitations.
