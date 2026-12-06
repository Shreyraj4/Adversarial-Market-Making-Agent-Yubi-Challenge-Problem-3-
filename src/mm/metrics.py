"""Aggregation helpers: Sharpe, drawdown, latency percentiles, paired CIs."""
from __future__ import annotations

import math
from statistics import mean, stdev
from typing import List, Sequence


def block_sharpe(equity: Sequence[float]) -> float:
    """Mean/std of per-block PnL increments (not annualised)."""
    if len(equity) < 3:
        return 0.0
    d = [b - a for a, b in zip(equity, equity[1:])]
    sd = stdev(d)
    return mean(d) / sd if sd > 0 else 0.0


def max_drawdown(equity: Sequence[float]) -> float:
    peak, mdd = float("-inf"), 0.0
    for e in equity:
        peak = max(peak, e)
        mdd = max(mdd, peak - e)
    return mdd


def percentile(xs: List[float], q: float) -> float:
    if not xs:
        return 0.0
    s = sorted(xs)
    i = min(len(s) - 1, max(0, int(math.ceil(q * len(s))) - 1))
    return s[i]


# two-sided 95% Student-t critical values for small n (df = n-1)
_T95 = {1: 12.71, 2: 4.30, 3: 3.18, 4: 2.78, 5: 2.57, 6: 2.45, 7: 2.36, 8: 2.31, 9: 2.26,
        10: 2.23, 14: 2.14, 19: 2.09, 29: 2.05, 59: 2.00}


def t95(df: int) -> float:
    if df in _T95:
        return _T95[df]
    for k in sorted(_T95):
        if df <= k:
            return _T95[k]
    return 1.96


def mean_ci(xs: Sequence[float]):
    n = len(xs)
    if n < 2:
        return (xs[0] if xs else 0.0), 0.0
    return mean(xs), t95(n - 1) * stdev(xs) / math.sqrt(n)
