"""AdaptiveMM: Avellaneda-Stoikov core + online adverse-selection defences.

Layers (each can be switched off for ablation):
  1. Fair value   m = ref + beta * flow       beta learned online (Kyle-lambda
                                              style regression of the ref's
                                              future move on signed tape flow)
  2. Inventory    r = m - gamma * var * tau * q   (A-S reservation price)
  3. Spread       A-S half-spread + toxicity (VPIN z-score) widening
                  + per-side realised-markout widening (learned from own fills)
                  + jump cool-down widening
  4. Pull         exposed side is withdrawn while VPIN z is extreme, with
                  hysteresis, so we are never the stale quote in a toxic burst
  5. Risk         hard position cap, soft cap (reduce-only side), size shrink
                  with toxicity, drawdown kill-switch (reduce-only), data guard
"""
from __future__ import annotations

import math
from collections import deque
from dataclasses import dataclass

from ..estimators import EWMA, VPIN, OnlineRegression
from ..sim import MarketMaker
from ..types import NO_QUOTE, Observation, Quote


@dataclass(frozen=True)
class AdaptiveParams:
    # Avellaneda-Stoikov
    gamma: float = 0.02
    k: float = 0.35
    tau: float = 50.0
    base_size: int = 5
    min_total_spread: int = 2
    # fair value / flow model
    flow_decay: float = 0.85
    pred_horizon: int = 12
    max_adj: float = 6.0
    use_flow: bool = True
    flow_mode: str = "protect"    # 'protect': widen only the exposed side; 'shift': translate both quotes
    # toxicity
    use_toxicity: bool = True
    vpin_bucket: int = 30
    vpin_n: int = 8
    c_tox: float = 0.4
    z_dead: float = 3.0
    tox_cap: float = 6.0
    z_pull: float = 6.0
    z_release: float = 1.0
    size_shrink: float = 0.15
    # realised markout feedback
    use_markout: bool = True
    markout_alpha: float = 0.05
    eta: float = 1.0
    markout_cap: float = 6.0
    # jumps
    jump_k: float = 6.0
    jump_cooldown: int = 15
    jump_widen: float = 3.0
    # risk
    max_pos: int = 50
    soft_frac: float = 0.8
    dd_limit: float = 400.0       # ticks*lots of drawdown (on ref mark) before kill-switch
    dd_cooldown: int = 200
    use_killswitch: bool = True


class AdaptiveMM(MarketMaker):
    name = "Adaptive"

    def __init__(self, params: AdaptiveParams | None = None):
        self.p = params or AdaptiveParams()
        p = self.p
        self.flow = 0.0
        self.reg = OnlineRegression()
        self.vpin = VPIN(p.vpin_bucket, p.vpin_n)
        self.sig_abs = EWMA(0.02)
        self.prev_ref = None
        self.pend_pred = deque()      # (t, flow, ref)
        self.pend_marks = deque()     # (due_t, fill)
        self.g = {1: EWMA(p.markout_alpha), -1: EWMA(p.markout_alpha)}
        self.jump_cd = 0
        self.pull = {1: 0, -1: 0}     # side(+1 = we are buyer / bid) pulled flags
        self.peak = None
        self.halt_until = -1
        self.kills = 0
        self.last_diag = {}

    # ------------------------------------------------------------------
    def _ingest(self, obs: Observation) -> None:
        p, t, ref = self.p, obs.t, obs.ref_px
        if self.prev_ref is not None:
            d = ref - self.prev_ref
            ad = abs(d)
            sig = max(1.2533 * self.sig_abs.value, 0.3)
            if self.sig_abs.n > 30 and ad > p.jump_k * sig:
                self.jump_cd = p.jump_cooldown
                ad = min(ad, 3.0 * sig)          # winsorise so a jump doesn't blow up sigma
            self.sig_abs.update(ad)
        self.prev_ref = ref
        self.jump_cd = max(0, self.jump_cd - 1)

        self.flow *= p.flow_decay
        for tr in obs.trades:
            self.flow += tr.aggressor * tr.sz
            self.vpin.add(tr.aggressor, tr.sz)

        # learn beta: flow now -> ref move over pred_horizon
        self.pend_pred.append((t, self.flow, ref))
        while self.pend_pred and self.pend_pred[0][0] + p.pred_horizon <= t:
            t0, f0, r0 = self.pend_pred.popleft()
            self.reg.update(f0, ref - r0)

        # learn realised markouts of our own fills
        for f in obs.fills:
            self.pend_marks.append((f.t + p.pred_horizon, f))
        while self.pend_marks and self.pend_marks[0][0] <= t:
            _, f = self.pend_marks.popleft()
            self.g[f.side].update(f.side * (ref - f.px))

    # ------------------------------------------------------------------
    def quote(self, obs: Observation) -> Quote:
        p, t = self.p, obs.t
        ref = obs.ref_px
        if not math.isfinite(ref):               # data guard
            self.last_diag = {"mode": "bad_data"}
            return NO_QUOTE
        self._ingest(obs)
        inv = obs.inventory

        # ---- kill-switch (drawdown measured on the ref mark) -------------
        equity = obs.cash + inv * ref
        if self.peak is None or equity > self.peak:
            self.peak = equity
        if p.use_killswitch and t >= self.halt_until and self.peak - equity > p.dd_limit:
            self.halt_until = t + p.dd_cooldown
            self.kills += 1
        halted = t < self.halt_until
        if halted and inv == 0:
            self.peak = equity                   # reset reference while flat
            self.last_diag = {"mode": "halted_flat"}
            return NO_QUOTE
        if halted:                               # reduce-only, at the ref mark
            r = int(round(ref))
            if inv > 0:
                self.last_diag = {"mode": "reduce"}
                return Quote(r - 50, 0, r, min(p.base_size, inv))
            self.last_diag = {"mode": "reduce"}
            return Quote(r, min(p.base_size, -inv), r + 50, 0)

        # ---- fair value ---------------------------------------------------
        adj = 0.0
        if p.use_flow:
            adj = max(-p.max_adj, min(p.max_adj, self.reg.beta * self.flow))
        m = ref + adj if p.flow_mode == "shift" else ref
        sig = max(1.2533 * self.sig_abs.value, 0.3)
        var = sig * sig

        # ---- A-S reservation price & half spread --------------------------
        r = m - p.gamma * var * p.tau * inv
        half = 0.5 * p.gamma * var * p.tau + math.log1p(p.gamma / p.k) / p.gamma

        z = self.vpin.z if p.use_toxicity else 0.0
        tox = min(p.tox_cap, p.c_tox * max(0.0, z - p.z_dead))
        jump = p.jump_widen if self.jump_cd > 0 else 0.0
        mk_b = mk_s = 0.0
        if p.use_markout:
            mk_b = min(p.markout_cap, p.eta * max(0.0, -self.g[1].value))
            mk_s = min(p.markout_cap, p.eta * max(0.0, -self.g[-1].value))
        bid_half = half + tox + jump + mk_b
        ask_half = half + tox + jump + mk_s
        if p.flow_mode == "protect":     # informed buyers (adj>0) lift asks: move ask up, not bid
            if adj > 0:
                ask_half += adj
            else:
                bid_half += -adj
        bid_px = math.floor(r - bid_half)
        ask_px = math.ceil(r + ask_half)
        if ask_px - bid_px < p.min_total_spread:
            bid_px, ask_px = math.floor(r - 1), math.ceil(r + 1)

        # ---- sizes ---------------------------------------------------------
        shrink = max(0.3, 1.0 - p.size_shrink * max(0.0, z))
        sz = max(1, int(round(p.base_size * shrink)))
        bid_sz = min(sz, max(0, p.max_pos - inv))
        ask_sz = min(sz, max(0, p.max_pos + inv))
        soft = p.soft_frac * p.max_pos
        if inv > soft:
            bid_sz = 0
        if inv < -soft:
            ask_sz = 0

        # ---- pull the exposed side under extreme toxicity (hysteresis) -----
        if p.use_toxicity:
            exposed = -1 if self.flow > 0 else 1   # buyers hit our asks (side -1)
            if z > p.z_pull:
                self.pull[exposed] = 1
            for s in (1, -1):
                if self.pull[s] and z < p.z_release:
                    self.pull[s] = 0
            if self.pull[1]:
                bid_sz = 0
            if self.pull[-1]:
                ask_sz = 0

        self.last_diag = {"mode": "quote", "m": m, "z": z, "beta": self.reg.beta,
                          "sig": sig, "tox": tox, "mk_b": mk_b, "mk_s": mk_s}
        return Quote(bid_px, bid_sz, ask_px, ask_sz)
