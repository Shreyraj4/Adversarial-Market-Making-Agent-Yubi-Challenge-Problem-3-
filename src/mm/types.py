"""Plain value types shared by the venue and the agents.

All prices are integer ticks and all sizes are integer lots, so cash and
inventory accounting is exact (no floating-point drift).
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Tuple

BUY = 1
SELL = -1


@dataclass(frozen=True)
class Quote:
    """One resting bid and one resting ask. A side with size 0 is pulled."""
    bid_px: int
    bid_sz: int
    ask_px: int
    ask_sz: int


NO_QUOTE = Quote(1, 0, 2, 0)


@dataclass(frozen=True)
class Fill:
    """One of OUR executions. side=+1 means we bought (our bid was hit)."""
    t: int
    side: int
    px: int
    sz: int


@dataclass(frozen=True)
class Trade:
    """Public tape print. aggressor=+1 means a buyer lifted the ask."""
    t: int
    aggressor: int
    px: int
    sz: int


@dataclass(frozen=True)
class Observation:
    """Everything an agent may see at the start of step t.

    The true fair value is NOT visible. ``ref_px`` is a lagged, noisy external
    reference feed (think index / other-venue price).
    """
    t: int
    ref_px: float
    best_bid: int
    best_ask: int
    trades: Tuple[Trade, ...]
    fills: Tuple[Fill, ...]
    inventory: int
    cash: int
