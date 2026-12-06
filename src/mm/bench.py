"""Benchmark CLI.

  python -m mm.bench --profile sample      # <1 min, used by `make run`
  python -m mm.bench --profile full        # held-out seeds, all regimes, ablations

Development seeds are 0..99 (used for tuning). Evaluation seeds start at 1000
and were never used to choose a parameter.
"""
from __future__ import annotations

import argparse
import json
import os
import time
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace
from statistics import mean

from .agents import ASMM, AdaptiveMM, AdaptiveParams, NaiveMM, PennyMM
from .metrics import block_sharpe, max_drawdown, mean_ci, percentile
from .sim import REGIMES, Simulator, make_config

EVAL_SEED0 = 1000

FACTORIES = {
    "Adaptive": lambda: AdaptiveMM(),
    "AS": lambda: ASMM(),
    "Naive": lambda: NaiveMM(),
    "Penny": lambda: PennyMM(),
}
ABLATIONS = {
    "Adaptive": lambda: AdaptiveMM(),
    "-flow": lambda: AdaptiveMM(AdaptiveParams(use_flow=False)),
    "-toxicity": lambda: AdaptiveMM(AdaptiveParams(use_toxicity=False)),
    "-markout": lambda: AdaptiveMM(AdaptiveParams(use_markout=False)),
    "-killswitch": lambda: AdaptiveMM(AdaptiveParams(use_killswitch=False)),
    "shift-mode": lambda: AdaptiveMM(AdaptiveParams(flow_mode="shift")),
}


def _episode(args):
    regime, shifted, steps, seed, mode, table = args
    facs = {"main": FACTORIES, "ablation": ABLATIONS}[table]
    sim = Simulator(make_config(regime, steps, shifted), seed)
    out = {}
    if mode == "solo":
        for name, f in facs.items():
            out[name] = sim.run({name: f()})[name]
    else:  # arena: all agents share one book and compete for fills
        agents = {n: f() for n, f in facs.items()}
        out = sim.run(agents)
    audit = dict(sim.audit)
    rows = {}
    for n, r in out.items():
        rows[n] = dict(pnl=r.pnl, sharpe=block_sharpe(r.equity), mdd=max_drawdown(r.equity),
                       inv_abs=r.inv_abs_sum / r.steps, inv_max=r.inv_abs_max, fills=len(r.fills),
                       volume=r.volume, edge=r.edge_sum / max(1, r.volume),
                       markout=r.markout_sum / max(1, r.volume), msgs=r.quote_msgs,
                       lat=r.latencies_ns[::5], viol=r.violations)
    return rows, audit


def evaluate(regime, shifted, steps, seeds, mode, table, jobs):
    tasks = [(regime, shifted, steps, s, mode, table) for s in seeds]
    if jobs > 1:
        with ProcessPoolExecutor(jobs) as ex:
            res = list(ex.map(_episode, tasks))
    else:
        res = [_episode(t) for t in tasks]
    agg = {}
    for name in res[0][0]:
        rows = [r[0][name] for r in res]
        pnl_m, pnl_ci = mean_ci([r["pnl"] for r in rows])
        lat = [x for r in rows for x in r["lat"]]
        agg[name] = dict(
            pnl=pnl_m, ci=pnl_ci, win=mean(1.0 if r["pnl"] > 0 else 0.0 for r in rows),
            sharpe=mean(r["sharpe"] for r in rows), mdd=mean(r["mdd"] for r in rows),
            inv_abs=mean(r["inv_abs"] for r in rows), inv_max=max(r["inv_max"] for r in rows),
            fills=mean(r["fills"] for r in rows), edge=mean(r["edge"] for r in rows),
            markout=mean(r["markout"] for r in rows), msgs=mean(r["msgs"] for r in rows),
            p50=percentile(lat, 0.5) / 1e3, p99=percentile(lat, 0.99) / 1e3,
            p999=percentile(lat, 0.999) / 1e3,
            viol=sum(sum(r["viol"].values()) for r in rows),
            per_seed=[r["pnl"] for r in rows])
    audit = {k: sum(r[1][k] for r in res) for k in res[0][1]}
    return agg, audit


def fmt(title, agg, audit=None):
    lines = [f"\n### {title}",
             "| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    for n, a in agg.items():
        lines.append(f"| {n} | {a['pnl']:,.0f} ± {a['ci']:,.0f} | {a['win']*100:.0f} | {a['sharpe']:.2f} | "
                     f"{a['mdd']:,.0f} | {a['inv_abs']:.1f} | {a['inv_max']} | {a['fills']:.0f} | "
                     f"{a['markout']:.2f} | {a['p99']:.0f} |")
    if audit is not None:
        lines.append(f"\nvenue audit counters (must be 0): {audit}")
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--profile", choices=["sample", "full"], default="sample")
    ap.add_argument("--jobs", type=int, default=max(1, min(4, os.cpu_count() or 1)))
    ap.add_argument("--out", default="results")
    a = ap.parse_args(argv)
    if a.profile == "sample":
        plan = dict(regimes=["toxic", "jumpy", "mixed"], seeds=6, steps=5000, ablation=False, shifted=True)
    else:
        plan = dict(regimes=list(REGIMES), seeds=20, steps=10000, ablation=True, shifted=True)
    seeds = list(range(EVAL_SEED0, EVAL_SEED0 + plan["seeds"]))
    os.makedirs(a.out, exist_ok=True)
    t0 = time.time()
    md, js = [f"# Benchmark ({a.profile}); steps/episode={plan['steps']}, seeds={seeds[0]}..{seeds[-1]}"], {}
    for shifted in ([False, True] if plan["shifted"] else [False]):
        tag = "OOS-shifted" if shifted else "in-distribution"
        for reg in plan["regimes"]:
            for mode in ("solo", "arena"):
                agg, audit = evaluate(reg, shifted, plan["steps"], seeds, mode, "main", a.jobs)
                md.append(fmt(f"{reg} | {tag} | {mode}", agg, audit))
                js[f"{reg}|{tag}|{mode}"] = {n: {k: v for k, v in x.items()} for n, x in agg.items()}
            if plan["ablation"]:
                agg, audit = evaluate(reg, shifted, plan["steps"], seeds, "solo", "ablation", a.jobs)
                md.append(fmt(f"ABLATION {reg} | {tag} | solo", agg, audit))
                js[f"ABL|{reg}|{tag}"] = agg
    md.append(f"\nelapsed: {time.time() - t0:.1f}s")
    text = "\n".join(md)
    print(text)
    with open(os.path.join(a.out, f"benchmark_{a.profile}.md"), "w") as f:
        f.write(text + "\n")
    with open(os.path.join(a.out, f"benchmark_{a.profile}.json"), "w") as f:
        json.dump(js, f)


if __name__ == "__main__":
    main()
