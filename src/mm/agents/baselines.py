"""Reference opponents. None of them models toxic flow."""
from __future__ import annotations

import math

from ..sim import MarketMaker
from ..types import NO_QUOTE, Observation, Quote


class NaiveMM(MarketMaker):
    """Fixed +/- half_spread around the reference price, no inventory control."""
    name = "Naive"

    def __init__(self, half: int = 2, size: int = 5):
        self.half, self.size = half, size

    def quote(self, obs: Observation) -> Quote:
        if not math.isfinite(obs.ref_px):
            return NO_QUOTE
        r = int(round(obs.ref_px))
        return Quote(r - self.half, self.size, r + self.half, self.size)


class ASMM(MarketMaker):
    """Avellaneda-Stoikov (2008) with EWMA volatility; no toxicity awareness."""
    name = "AS"

    def __init__(self, gamma: float = 0.02, k: float = 0.35, tau: float = 50.0,
                 size: int = 5, max_pos: int = 50):
        self.g, self.k, self.tau, self.size, self.max_pos = gamma, k, tau, size, max_pos
        self.prev = None
        self.var = 0.36

    def quote(self, obs: Observation) -> Quote:
        ref = obs.ref_px
        if not math.isfinite(ref):
            return NO_QUOTE
        if self.prev is not None:
            self.var += 0.02 * ((ref - self.prev) ** 2 - self.var)
        self.prev = ref
        # observed ref variance contains 2*noise^2; keep it, it is part of reality
        r = ref - self.g * self.var * self.tau * obs.inventory
        half = 0.5 * self.g * self.var * self.tau + math.log1p(self.g / self.k) / self.g
        bid, ask = math.floor(r - half), math.ceil(r + half)
        return Quote(bid, self.size, ask, self.size)


class PennyMM(MarketMaker):
    """Aggressive competitor: improves the best quote by one tick (inside +/-1 of ref)."""
    name = "Penny"

    def __init__(self, size: int = 5):
        self.size = size

    def quote(self, obs: Observation) -> Quote:
        ref = obs.ref_px
        if not math.isfinite(ref):
            return NO_QUOTE
        r = int(round(ref))
        bid = min(obs.best_bid + 1, r - 1)
        ask = max(obs.best_ask - 1, r + 1)
        if obs.inventory > 25:
            bid = r - 4
        if obs.inventory < -25:
            ask = r + 4
        return Quote(bid, self.size, ask, self.size)
