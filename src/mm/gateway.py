"""Venue-side pre-trade risk gateway.

Independent of any agent logic: whatever an agent returns, the quote that
reaches the book satisfies the invariants below. This is defence in depth --
the agent has its own risk layer, but correctness of the *system* does not
depend on the agent being bug free.

Invariants enforced on every accepted quote
  G1  prices and sizes are finite ints; prices >= 1
  G2  0 <= size <= max_size
  G3  bid_sz <= max_pos - inventory and ask_sz <= max_pos + inventory,
      so |inventory| <= max_pos can never be breached by fills
  G4  quotes lie inside +/- band ticks of the reference price (fat-finger)
  G5  a live bid is strictly below a live ask (no self-cross / lock)
"""
from __future__ import annotations

import math
from collections import Counter

from .types import NO_QUOTE, Quote


def _as_int(x):
    try:
        if isinstance(x, bool):
            return None
        if isinstance(x, float) and not math.isfinite(x):
            return None
        return int(x) if float(x) == int(x) else int(math.floor(x))
    except (TypeError, ValueError, OverflowError):
        return None


class Gateway:
    def __init__(self, max_pos: int, max_size: int, band: int):
        self.max_pos = max_pos
        self.max_size = max_size
        self.band = band
        self.violations: Counter = Counter()

    def sanitize(self, q, inventory: int, ref_px: float) -> Quote:
        if not isinstance(q, Quote):
            self.violations["not_a_quote"] += 1
            return NO_QUOTE
        bp, bs, ap, asz = (_as_int(q.bid_px), _as_int(q.bid_sz),
                           _as_int(q.ask_px), _as_int(q.ask_sz))
        if None in (bp, bs, ap, asz):
            self.violations["non_finite"] += 1
            return NO_QUOTE
        # G1 / G2 sizes
        if bs < 0 or asz < 0:
            self.violations["negative_size"] += 1
        bs = min(max(bs, 0), self.max_size)
        asz = min(max(asz, 0), self.max_size)
        # G3 position room
        room_b = max(0, self.max_pos - inventory)
        room_a = max(0, self.max_pos + inventory)
        if bs > room_b:
            self.violations["position_cap_bid"] += 1
            bs = room_b
        if asz > room_a:
            self.violations["position_cap_ask"] += 1
            asz = room_a
        # G1 prices / G4 band
        if bp < 1 or ap < 1:
            self.violations["bad_price"] += 1
            bp, ap = max(bp, 1), max(ap, 1)
        lo, hi = ref_px - self.band, ref_px + self.band
        if bs and not (lo <= bp <= hi):
            self.violations["band_bid"] += 1
            bs = 0
        if asz and not (lo <= ap <= hi):
            self.violations["band_ask"] += 1
            asz = 0
        # G5 no self-cross
        if bs and asz and bp >= ap:
            self.violations["self_cross"] += 1
            bs = asz = 0
        return Quote(bp, bs, ap, asz)
