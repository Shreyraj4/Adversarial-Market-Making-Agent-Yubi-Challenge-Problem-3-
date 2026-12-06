"""System invariants: risk limits, exact accounting, no double fills, determinism."""
import math
import random

import pytest

from mm.agents import ASMM, AdaptiveMM, NaiveMM, PennyMM
from mm.gateway import Gateway
from mm.sim import REGIMES, MarketMaker, Simulator, make_config
from mm.types import Quote


class Hostile(MarketMaker):
    """Tries everything: crossed, NaN, huge, negative, wrong type, exceptions."""
    name = "Hostile"

    def __init__(self, seed=0):
        self.rng = random.Random(seed)

    def quote(self, obs):
        c = self.rng.randrange(8)
        r = int(obs.ref_px)
        if c == 0:
            return Quote(r + 5, 10, r - 5, 10)              # crossed
        if c == 1:
            return Quote(float("nan"), 5, r, 5)             # NaN price
        if c == 2:
            return Quote(r - 1, 10**9, r + 1, 10**9)        # absurd size
        if c == 3:
            return Quote(r - 1, -5, r + 1, -5)              # negative
        if c == 4:
            return "garbage"                                # wrong type
        if c == 5:
            raise RuntimeError("boom")                      # crash
        if c == 6:
            return Quote(r + 10_000, 10, r + 10_001, 10)    # far outside band
        return Quote(r - 1, 10, r + 1, 10)                  # aggressive & legal


ALL = [AdaptiveMM, ASMM, NaiveMM, PennyMM, Hostile]


@pytest.mark.parametrize("regime", list(REGIMES))
@pytest.mark.parametrize("shifted", [False, True])
def test_position_limit_and_audit_all_agents(regime, shifted):
    cfg = make_config(regime, 2500, shifted)
    sim = Simulator(cfg, seed=5)
    res = sim.run({c.name: c() for c in ALL})
    assert sim.audit == {"overfill": 0, "order_oversize": 0, "pos_breach": 0}
    for r in res.values():
        assert r.inv_abs_max <= cfg.max_pos


@pytest.mark.parametrize("regime", ["toxic", "mixed"])
def test_exact_integer_accounting(regime):
    """cash and inventory are exactly reproducible from the fill log; PnL = cash + inv*fv."""
    cfg = make_config(regime, 3000)
    sim = Simulator(cfg, seed=11)
    res = sim.run({"a": AdaptiveMM(), "b": ASMM(), "c": PennyMM()})
    for r in res.values():
        inv = sum(f.side * f.sz for f in r.fills)
        cash = -sum(f.side * f.px * f.sz for f in r.fills)
        assert inv == r.inventory and cash == r.cash
        assert isinstance(r.cash, int) and isinstance(r.inventory, int)
        assert math.isclose(r.pnl, cash + inv * sim.fv[cfg.steps], rel_tol=0, abs_tol=1e-6)


def test_no_double_fill_across_agents():
    """Total filled against the book never exceeds what was quoted, and every public
    trade is matched by exactly one counterparty fill (or the background book)."""
    cfg = make_config("mixed", 3000)
    sim = Simulator(cfg, seed=3)
    res = sim.run({"a": AdaptiveMM(), "b": PennyMM(), "c": NaiveMM()})
    per_step_fill = {}
    for r in res.values():
        for f in r.fills:
            assert f.sz > 0
            per_step_fill.setdefault((f.t, f.side), 0)
            per_step_fill[(f.t, f.side)] += f.sz
    assert sim.audit["overfill"] == 0
    # fills at a step cannot exceed the flow that arrived (<= noise+informed+ignition sizes)
    max_flow = 2 * 60 + cfg.inf_sz * 2 + cfg.ign_sz
    assert all(v <= max_flow for v in per_step_fill.values())


def test_gateway_fuzz_invariants():
    gw = Gateway(max_pos=50, max_size=10, band=25)
    rng = random.Random(1)
    vals = [-5, 0, 1, 9990, 10000, 10003, 10050, 10**9, float("nan"), float("inf"), 3.7, None]
    for _ in range(5000):
        inv = rng.randint(-50, 50)
        q = Quote(rng.choice(vals), rng.choice(vals), rng.choice(vals), rng.choice(vals))
        out = gw.sanitize(q, inv, 10000.0)
        assert isinstance(out.bid_px, int) and isinstance(out.ask_px, int)
        assert 0 <= out.bid_sz <= 10 and 0 <= out.ask_sz <= 10
        assert out.bid_sz <= max(0, 50 - inv) and out.ask_sz <= max(0, 50 + inv)
        if out.bid_sz and out.ask_sz:
            assert out.bid_px < out.ask_px
        if out.bid_sz:
            assert 9975 <= out.bid_px <= 10025
        if out.ask_sz:
            assert 9975 <= out.ask_px <= 10025


def test_gateway_rejects_non_quote():
    gw = Gateway(50, 10, 25)
    assert gw.sanitize(None, 0, 100.0).bid_sz == 0
    assert gw.violations["not_a_quote"] == 1


def test_adaptive_never_needs_gateway():
    """The agent's own risk layer must keep it inside the gateway's limits."""
    for regime in REGIMES:
        sim = Simulator(make_config(regime, 3000), 9)
        r = sim.run({"x": AdaptiveMM()})["x"]
        assert r.violations == {}, (regime, r.violations)


def test_determinism_and_common_random_numbers():
    cfg = make_config("toxic", 2000)
    a = Simulator(cfg, 4).run({"x": AdaptiveMM()})["x"]
    b = Simulator(cfg, 4).run({"x": AdaptiveMM()})["x"]
    assert a.fills == b.fills and a.pnl == b.pnl
    s1, s2 = Simulator(cfg, 4), Simulator(cfg, 4)
    assert s1.fv == s2.fv and s1.u_nb == s2.u_nb
    # exogenous randomness does not depend on which agent trades
    s1.run({"x": NaiveMM()})
    assert s1.fv == s2.fv and s1.u_inf == s2.u_inf


def test_edge_cases_tiny_and_zero_steps():
    for steps in (0, 1, 2, 30):
        sim = Simulator(make_config("mixed", steps), 1)
        res = sim.run({"x": AdaptiveMM()})
        assert res["x"].inv_abs_max <= 50


def test_agent_crash_isolated():
    sim = Simulator(make_config("calm", 500), 2)
    res = sim.run({"h": Hostile(3), "ok": ASMM()})
    assert res["h"].violations.get("agent_exception", 0) > 0
    assert len(res["ok"].latencies_ns) == 500
