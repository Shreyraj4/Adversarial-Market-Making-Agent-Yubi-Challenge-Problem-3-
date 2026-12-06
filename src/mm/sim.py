"""Discrete-time limit-order-book venue with adversarial order flow.

One step = one decision tick. Per step:
  1. every agent sees an Observation and returns a Quote
  2. the Gateway sanitises each quote
  3. flow arrives (noise, informed, momentum-ignition) and is matched with
     price-then-time priority against all agents plus a wide background book
  4. fills / tape are queued for the next Observation

Flow is *adversarial* in three ways:
  * informed traders see the fair value ``horizon`` steps ahead and only trade
    when a quote is stale by more than ``inf_edge`` ticks (adverse selection),
  * toxic episodes: persistent drift + a multiplied informed arrival rate,
  * momentum ignition: one-sided uninformed bursts that look toxic but carry
    no information (a trap for agents that over-react to flow).

All random draws are pre-generated per seed and independent of the agents'
quotes (common random numbers), so different agents face identical flow and
paired comparisons are meaningful.
"""
from __future__ import annotations

import math
import random
import time
from dataclasses import dataclass, field, replace
from typing import Dict, List

from .gateway import Gateway
from .types import BUY, SELL, Fill, Observation, Quote, Trade

P0 = 10_000.0  # starting fair value in ticks


@dataclass(frozen=True)
class MarketConfig:
    steps: int = 10_000
    # fair value
    sigma: float = 0.6            # diffusion, ticks / sqrt(step)
    jump_p: float = 0.0003
    jump_size: float = 8.0        # ticks (scaled by U(0.5,1.5))
    toxic_start_p: float = 0.0
    toxic_len: float = 120.0
    toxic_drift: float = 0.2      # ticks / step during a toxic episode
    toxic_mult: float = 8.0       # informed arrival multiplier in an episode
    # uninformed flow: P(buy) per step = A * exp(-k * distance_to_fair)
    A: float = 0.30
    k: float = 0.35
    noise_mean_sz: float = 3.0
    # informed flow
    p_inf: float = 0.015
    inf_edge: float = 0.5
    inf_sz: int = 8
    horizon: int = 12             # how far ahead informed traders see
    conv_thresh: float = 4.0      # informed trade more when conviction (|fv[t+h]-ref|) exceeds this
    # momentum ignition
    ign_start_p: float = 0.0
    ign_len: int = 15
    ign_sz: int = 6
    # reference feed seen by agents
    ref_lag: int = 4
    ref_noise: float = 0.3
    # background liquidity
    bg_half: int = 6
    bg_sz: int = 50
    # risk limits enforced by the gateway
    max_pos: int = 50
    max_size: int = 10
    band: int = 25
    markout_h: int = 20
    sample_every: int = 50


REGIMES: Dict[str, dict] = {
    "calm": dict(p_inf=0.008, jump_p=0.0002),
    "toxic": dict(p_inf=0.02, toxic_start_p=1 / 600),
    "jumpy": dict(jump_p=0.003, jump_size=10.0),
    "ignition": dict(ign_start_p=1 / 500),
    "mixed": dict(toxic_start_p=1 / 900, jump_p=0.001, ign_start_p=1 / 900),
}


def make_config(regime: str, steps: int, shifted: bool = False) -> MarketConfig:
    cfg = replace(MarketConfig(steps=steps), **REGIMES[regime])
    if shifted:  # out-of-distribution perturbation: nothing the agent was tuned on
        cfg = replace(cfg, sigma=cfg.sigma * 1.4, k=cfg.k * 0.7, A=cfg.A * 0.7,
                      ref_lag=6, horizon=16, ref_noise=0.5, p_inf=cfg.p_inf * 1.3)
    return cfg


class MarketMaker:
    """Agent interface used by the venue."""
    name = "agent"

    def quote(self, obs: Observation) -> Quote:  # pragma: no cover - interface
        raise NotImplementedError


@dataclass
class AgentResult:
    name: str
    pnl: float = 0.0
    inventory: int = 0
    cash: int = 0
    fills: List[Fill] = field(default_factory=list)
    equity: List[float] = field(default_factory=list)   # sampled
    inv_abs_sum: float = 0.0
    inv_abs_max: int = 0
    edge_sum: float = 0.0        # sum side*(fv_t - px)*sz  (spread captured)
    markout_sum: float = 0.0     # sum side*(fv_{t+H} - px)*sz
    volume: int = 0
    quote_msgs: int = 0
    latencies_ns: List[int] = field(default_factory=list)
    violations: dict = field(default_factory=dict)
    steps: int = 0


class Simulator:
    def __init__(self, cfg: MarketConfig, seed: int):
        self.cfg = cfg
        self.seed = seed
        self._generate(seed)

    # -- exogenous randomness (independent of agents) ----------------------
    def _generate(self, seed: int) -> None:
        c = self.cfg
        n = c.steps + c.horizon + c.markout_h + 2
        rng = random.Random(seed * 7919 + 13)
        fv = [P0]
        toxic = [0] * n
        ign = [0] * n
        t_rem, t_dir, i_rem, i_dir = 0, 0, 0, 0
        for t in range(n):
            if t_rem <= 0 and rng.random() < c.toxic_start_p:
                t_rem = 10 + int(rng.expovariate(1.0 / c.toxic_len))
                t_dir = rng.choice((-1, 1))
            mu = 0.0
            if t_rem > 0:
                mu = t_dir * c.toxic_drift
                toxic[t] = 1
                t_rem -= 1
            if i_rem <= 0 and rng.random() < c.ign_start_p:
                i_rem = c.ign_len
                i_dir = rng.choice((-1, 1))
            if i_rem > 0:
                ign[t] = i_dir
                i_rem -= 1
            step = mu + c.sigma * rng.gauss(0.0, 1.0)
            if rng.random() < c.jump_p:
                step += rng.choice((-1, 1)) * c.jump_size * (0.5 + rng.random())
            fv.append(max(fv[-1] + step, 100.0))
        self.fv, self.toxic, self.ign = fv, toxic, ign
        fr = random.Random(seed * 104729 + 7)
        m = c.steps
        self.u_nb = [fr.random() for _ in range(m)]
        self.u_ns = [fr.random() for _ in range(m)]
        self.sz_nb = [1 + int(fr.expovariate(1.0 / max(c.noise_mean_sz - 1, 1e-9))) for _ in range(m)]
        self.sz_ns = [1 + int(fr.expovariate(1.0 / max(c.noise_mean_sz - 1, 1e-9))) for _ in range(m)]
        self.u_inf = [fr.random() for _ in range(m)]
        self.sz_inf = [max(1, int(c.inf_sz * (0.5 + fr.random()))) for _ in range(m)]
        self.ref_noise = [fr.gauss(0.0, c.ref_noise) for _ in range(m)]

    def ref_at(self, t: int) -> float:
        return self.fv[max(0, t - self.cfg.ref_lag)] + self.ref_noise[min(t, self.cfg.steps - 1)]

    # -- matching ----------------------------------------------------------
    def run(self, agents: Dict[str, MarketMaker]) -> Dict[str, AgentResult]:
        c = self.cfg
        names = list(agents)
        gw = {a: Gateway(c.max_pos, c.max_size, c.band) for a in names}
        res = {a: AgentResult(name=a) for a in names}
        inv = {a: 0 for a in names}
        cash = {a: 0 for a in names}
        last_q: Dict[str, Quote] = {}
        prio = {(a, s): (0, 0) for a in names for s in (BUY, SELL)}  # (px, ts)
        pend_fills = {a: [] for a in names}
        tape: List[Trade] = []
        bb, ba = int(P0) - c.bg_half, int(P0) + c.bg_half
        self.audit = {"overfill": 0, "order_oversize": 0, "pos_breach": 0}
        fv = self.fv

        for t in range(c.steps):
            ref = self.ref_at(t)
            tape_t = tuple(tape)
            tape = []
            # 1-2: collect and sanitise quotes
            book_bids, book_asks = [], []   # (px, ts, order, [remaining], owner)
            bgc = int(round(fv[max(0, t - c.ref_lag)]))
            book_bids.append((bgc - c.bg_half, -1, -1, [c.bg_sz], None))
            book_asks.append((bgc + c.bg_half, -1, -1, [c.bg_sz], None))
            quoted = {}
            for idx, a in enumerate(names):
                obs = Observation(t, ref, bb, ba, tape_t, tuple(pend_fills[a]), inv[a], cash[a])
                pend_fills[a] = []
                t0 = time.perf_counter_ns()
                try:
                    q = agents[a].quote(obs)
                except Exception:  # an agent crash must not take the venue down
                    gw[a].violations["agent_exception"] += 1
                    q = None
                res[a].latencies_ns.append(time.perf_counter_ns() - t0)
                q = gw[a].sanitize(q, inv[a], ref)
                prev = last_q.get(a)
                if prev is None or prev != q:
                    res[a].quote_msgs += (prev is None or prev.bid_px != q.bid_px or prev.bid_sz != q.bid_sz) \
                        + (prev is None or prev.ask_px != q.ask_px or prev.ask_sz != q.ask_sz)
                # time priority is kept only while price (and liveness) is unchanged
                for side, px, sz in ((BUY, q.bid_px, q.bid_sz), (SELL, q.ask_px, q.ask_sz)):
                    ppx, pts = prio[(a, side)]
                    was_live = prev is not None and (prev.bid_sz if side == BUY else prev.ask_sz) > 0
                    if not was_live or ppx != px:
                        prio[(a, side)] = (px, t)
                last_q[a] = q
                quoted[a] = (q.bid_sz, q.ask_sz)
                if q.bid_sz:
                    book_bids.append((q.bid_px, prio[(a, BUY)][1], idx, [q.bid_sz], a))
                if q.ask_sz:
                    book_asks.append((q.ask_px, prio[(a, SELL)][1], idx, [q.ask_sz], a))
            book_bids.sort(key=lambda x: (-x[0], x[1], x[2]))
            book_asks.sort(key=lambda x: (x[0], x[1], x[2]))
            bb, ba = book_bids[0][0], book_asks[0][0]

            # 3: flow
            fvt, fvf = fv[t], fv[t + c.horizon]
            orders = []  # (aggressor, size)
            dist_b = max(ba - fvt, 0.0)
            dist_s = max(fvt - bb, 0.0)
            if self.u_nb[t] < min(1.0, c.A * math.exp(-c.k * dist_b)):
                orders.append((BUY, self.sz_nb[t]))
            if self.u_ns[t] < min(1.0, c.A * math.exp(-c.k * dist_s)):
                orders.append((SELL, self.sz_ns[t]))
            conv = abs(fvf - fv[max(0, t - c.ref_lag)])
            hot = self.toxic[t] or conv > c.conv_thresh
            p_inf = min(1.0, c.p_inf * (c.toxic_mult if hot else 1.0))
            if self.u_inf[t] < p_inf:
                eb, es = fvf - ba, bb - fvf
                if eb > c.inf_edge and eb >= es:
                    orders.append((BUY, self.sz_inf[t]))
                elif es > c.inf_edge:
                    orders.append((SELL, self.sz_inf[t]))
            if self.ign[t]:
                orders.append((self.ign[t], c.ign_sz))

            for aggr, size in orders:
                book = book_asks if aggr == BUY else book_bids
                left = size
                for px, ts, idx, rem, owner in book:
                    if left <= 0:
                        break
                    take = min(left, rem[0])
                    if take <= 0:
                        continue
                    rem[0] -= take
                    left -= take
                    tape.append(Trade(t, aggr, px, take))
                    if owner is not None:
                        side = -aggr  # aggressor buys -> we sold
                        f = Fill(t, side, px, take)
                        pend_fills[owner].append(f)
                        res[owner].fills.append(f)
                        inv[owner] += side * take
                        cash[owner] -= side * px * take
                if left < 0:
                    self.audit["order_oversize"] += 1
            # audit invariants
            for a in names:
                qb, qa = quoted[a]
                filled_b = qb - next((r[3][0] for r in book_bids if r[4] == a), qb)
                filled_a = qa - next((r[3][0] for r in book_asks if r[4] == a), qa)
                if filled_b > qb or filled_a > qa or filled_b < 0 or filled_a < 0:
                    self.audit["overfill"] += 1
                if abs(inv[a]) > c.max_pos:
                    self.audit["pos_breach"] += 1
                r = res[a]
                ai = abs(inv[a])
                r.inv_abs_sum += ai
                if ai > r.inv_abs_max:
                    r.inv_abs_max = ai
                if t % c.sample_every == 0:
                    r.equity.append(cash[a] + inv[a] * fv[t])

        for a in names:
            r = res[a]
            r.inventory, r.cash, r.steps = inv[a], cash[a], c.steps
            r.pnl = cash[a] + inv[a] * fv[c.steps]
            r.violations = dict(gw[a].violations)
            for f in r.fills:
                r.volume += f.sz
                r.edge_sum += f.side * (fv[f.t] - f.px) * f.sz
                r.markout_sum += f.side * (fv[f.t + c.markout_h] - f.px) * f.sz
        return res
