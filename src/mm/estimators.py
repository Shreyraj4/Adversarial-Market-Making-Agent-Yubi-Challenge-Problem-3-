"""Small online estimators used by the adaptive agent (O(1) per update)."""
from __future__ import annotations

import math
from collections import deque


class EWMA:
    def __init__(self, alpha: float, init: float = 0.0):
        self.alpha = alpha
        self.value = init
        self.n = 0

    def update(self, x: float) -> float:
        self.n += 1
        a = 1.0 if self.n == 1 else self.alpha
        self.value += a * (x - self.value)
        return self.value


class OnlineRegression:
    """1-D regression through the origin with exponential forgetting.

    beta = Sxy / (Sxx + ridge). The ridge shrinks beta toward 0 while data is
    scarce, so an untrained model never moves quotes.
    """

    def __init__(self, forget: float = 0.999, ridge: float = 50.0):
        self.forget = forget
        self.ridge = ridge
        self.sxx = 0.0
        self.sxy = 0.0

    def update(self, x: float, y: float) -> None:
        self.sxx = self.forget * self.sxx + x * x
        self.sxy = self.forget * self.sxy + x * y

    @property
    def beta(self) -> float:
        return self.sxy / (self.sxx + self.ridge)


class VPIN:
    """Volume-bucketed order-flow imbalance (Easley, Lopez de Prado, O'Hara).

    Trades are poured into equal-volume buckets; each bucket's toxicity is
    |buy - sell| / bucket_volume. VPIN is the mean over the last ``n`` buckets.
    A slow running mean/variance of VPIN gives a z-score that is robust to the
    market's normal level of one-sidedness.
    """

    def __init__(self, bucket_vol: int = 30, n: int = 8, slow_alpha: float = 0.01):
        self.bucket_vol = bucket_vol
        self.buf = deque(maxlen=n)
        self.buy = 0.0
        self.sell = 0.0
        self.mean = EWMA(slow_alpha)
        self.var = EWMA(slow_alpha)
        self.vpin = 0.0
        self.z = 0.0

    def add(self, aggressor: int, size: int) -> None:
        rem = float(size)
        while rem > 0:
            room = self.bucket_vol - (self.buy + self.sell)
            take = min(rem, room)
            if aggressor > 0:
                self.buy += take
            else:
                self.sell += take
            rem -= take
            if self.buy + self.sell >= self.bucket_vol - 1e-9:
                self.buf.append(abs(self.buy - self.sell) / self.bucket_vol)
                self.buy = self.sell = 0.0
                self._refresh()

    def _refresh(self) -> None:
        self.vpin = sum(self.buf) / len(self.buf)
        if self.mean.n >= 20:   # warm-up before scoring
            sd = math.sqrt(max(self.var.value, 1e-4))
            self.z = (self.vpin - self.mean.value) / sd
        m0 = self.mean.value
        self.mean.update(self.vpin)
        self.var.update((self.vpin - m0) ** 2)
