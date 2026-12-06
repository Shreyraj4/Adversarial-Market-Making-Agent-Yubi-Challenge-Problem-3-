"""Behavioural tests for the adaptive agent and its estimators."""
import math
import random

from mm.agents import AdaptiveMM, AdaptiveParams
from mm.estimators import EWMA, VPIN, OnlineRegression
from mm.types import Fill, Observation, Trade


def obs(t, ref=10000.0, inv=0, cash=0, trades=(), fills=(), bb=9994, ba=10006):
    return Observation(t, ref, bb, ba, tuple(trades), tuple(fills), inv, cash)


def warm(agent, n=120, ref=10000.0, seed=0):
    rng = random.Random(seed)
    for t in range(n):
        agent.quote(obs(t, ref + rng.gauss(0, 0.4)))
    return n


def test_quotes_never_cross_and_are_int_ticks():
    a = AdaptiveMM()
    rng = random.Random(2)
    ref = 10000.0
    for t in range(2000):
        ref += rng.gauss(0, 0.6)
        q = a.quote(obs(t, ref, inv=rng.randint(-50, 50)))
        assert isinstance(q.bid_px, int) and isinstance(q.ask_px, int)
        if q.bid_sz and q.ask_sz:
            assert q.bid_px < q.ask_px
        assert q.bid_sz >= 0 and q.ask_sz >= 0


def test_inventory_skew_direction():
    a, b = AdaptiveMM(), AdaptiveMM()
    t = warm(a)
    warm(b)
    flat = a.quote(obs(t))
    long_ = b.quote(obs(t, inv=30))
    assert long_.bid_px <= flat.bid_px and long_.ask_px <= flat.ask_px  # shift down to sell
    assert long_.ask_px < flat.ask_px or long_.bid_px < flat.bid_px


def test_position_room_respected_and_soft_limit_is_reduce_only():
    a = AdaptiveMM()
    t = warm(a)
    q = a.quote(obs(t, inv=45))          # > 0.8 * 50
    assert q.bid_sz == 0 and q.ask_sz > 0
    q = a.quote(obs(t + 1, inv=-45))
    assert q.ask_sz == 0 and q.bid_sz > 0
    q = a.quote(obs(t + 2, inv=50))
    assert q.bid_sz == 0


def test_widens_after_jump_in_reference():
    a = AdaptiveMM()
    t = warm(a)
    calm = a.quote(obs(t))
    j = a.quote(obs(t + 1, ref=10015.0))   # 15-tick jump
    j = a.quote(obs(t + 2, ref=10015.0))
    calm_spread = calm.ask_px - calm.bid_px
    assert j.ask_px - j.bid_px >= calm_spread + 2


def test_one_sided_flow_protects_exposed_side():
    a = AdaptiveMM()
    t = warm(a)
    base = a.quote(obs(t))
    # teach beta > 0: persistent buy flow followed by ref rising
    ref = 10000.0
    for i in range(300):
        ref += 0.25
        tr = [Trade(t + i, 1, int(ref) + 3, 4)]
        a.quote(obs(t + 1 + i, ref, trades=tr))
    q = a.quote(obs(t + 400, ref, trades=[Trade(t + 400, 1, int(ref) + 3, 8)]))
    assert a.reg.beta > 0
    ask_dist = q.ask_px - ref
    bid_dist = ref - q.bid_px
    assert ask_dist > bid_dist            # exposed (ask) side is further from ref


def test_markout_feedback_widens_the_side_that_is_picked_off():
    a = AdaptiveMM()
    t = warm(a)
    base = a.quote(obs(t))
    ref = 10000.0
    # we keep buying at 10000 and ref keeps falling -> negative markouts on our bids
    for i in range(80):
        ref -= 1.0
        f = Fill(t + i, 1, 10000, 3)
        a.quote(obs(t + 1 + i, ref, fills=[f], inv=0))
    q = a.quote(obs(t + 200, ref))
    assert a.g[1].value < -1.0
    assert (ref - q.bid_px) > (q.ask_px - ref) - 0.0 or a.last_diag["mk_b"] > 0
    assert a.last_diag["mk_b"] > 0 and a.last_diag["mk_s"] == 0


def test_killswitch_reduce_only_then_flat_stops_quoting():
    a = AdaptiveMM(AdaptiveParams(dd_limit=50.0, dd_cooldown=50))
    t = warm(a)
    a.quote(obs(t, ref=10000.0, inv=20, cash=-20 * 10000))
    # ref drops 10 ticks on 20 lots = -200 equity -> trips kill-switch
    q = a.quote(obs(t + 1, ref=9990.0, inv=20, cash=-20 * 10000))
    assert a.kills == 1
    assert q.bid_sz == 0 and 0 < q.ask_sz <= 5          # reduce only
    q = a.quote(obs(t + 2, ref=9990.0, inv=-8, cash=0))
    assert q.ask_sz == 0 and q.bid_sz > 0
    q = a.quote(obs(t + 3, ref=9990.0, inv=0, cash=0))
    assert q.bid_sz == 0 and q.ask_sz == 0               # flat & halted -> no risk


def test_bad_data_guard():
    a = AdaptiveMM()
    for bad in (float("nan"), float("inf"), float("-inf")):
        q = a.quote(obs(0, ref=bad))
        assert q.bid_sz == 0 and q.ask_sz == 0
    # and it recovers
    t = warm(a)
    assert a.quote(obs(t)).bid_sz > 0


def test_sizes_shrink_with_toxicity():
    a = AdaptiveMM()
    t = warm(a, 200)
    for i in range(400):         # build VPIN baseline of balanced flow
        a.quote(obs(t + i, trades=[Trade(t + i, 1 if i % 2 else -1, 10000, 3)]))
    base = a.quote(obs(t + 401))
    for i in range(60):          # then a one-sided burst
        q = a.quote(obs(t + 500 + i, trades=[Trade(t + 500 + i, 1, 10003, 8)]))
    assert a.vpin.z > 3
    assert q.ask_sz == 0 or q.ask_sz <= base.ask_sz   # pulled or shrunk, never larger


# ---------------------------------------------------------------- estimators
def test_online_regression_recovers_beta():
    rng = random.Random(0)
    r = OnlineRegression(forget=0.9995, ridge=1.0)
    for _ in range(5000):
        x = rng.gauss(0, 10)
        r.update(x, 0.37 * x + rng.gauss(0, 2))
    assert abs(r.beta - 0.37) < 0.02


def test_regression_untrained_is_zero():
    assert OnlineRegression().beta == 0.0


def test_vpin_bounds_and_signs():
    v = VPIN(bucket_vol=10, n=4)
    for _ in range(50):
        v.add(1, 3)
    assert 0.99 <= v.vpin <= 1.0
    v2 = VPIN(bucket_vol=10, n=4)
    for i in range(200):
        v2.add(1 if i % 2 else -1, 5)
    assert v2.vpin < 0.05
    assert all(0 <= x <= 1 for x in v.buf)


def test_vpin_conserves_volume_across_buckets():
    v = VPIN(bucket_vol=7, n=1000)
    total = 0
    rng = random.Random(1)
    for _ in range(300):
        s = rng.randint(1, 20)
        total += s
        v.add(rng.choice((-1, 1)), s)
    assert math.isclose(len(v.buf) * 7 + v.buy + v.sell, total, abs_tol=1e-6)


def test_ewma():
    e = EWMA(0.5)
    e.update(10)
    assert e.value == 10
    e.update(0)
    assert e.value == 5
