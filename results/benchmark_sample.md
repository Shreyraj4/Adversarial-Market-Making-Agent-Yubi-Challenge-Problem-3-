# Benchmark (sample); steps/episode=5000, seeds=1000..1005

### toxic | in-distribution | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 4,729 ± 398 | 100 | 1.93 | 30 | 2.3 | 9 | 974 | 2.13 | 20 |
| AS | 4,801 ± 415 | 100 | 1.73 | 52 | 2.5 | 11 | 1065 | 1.97 | 3 |
| Naive | -1,428 ± 7,184 | 50 | -0.02 | 4,367 | 30.4 | 50 | 1629 | 0.80 | 2 |
| Penny | -2,911 ± 5,104 | 33 | -0.14 | 4,139 | 20.4 | 50 | 2028 | 0.37 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### toxic | in-distribution | arena
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 71 ± 282 | 67 | 0.07 | 157 | 1.5 | 9 | 107 | 1.19 | 22 |
| AS | 93 ± 168 | 83 | 0.09 | 125 | 1.6 | 10 | 146 | 1.16 | 3 |
| Naive | -4,375 ± 7,662 | 17 | -0.15 | 5,587 | 37.3 | 50 | 352 | -0.88 | 2 |
| Penny | -3,747 ± 5,409 | 33 | -0.19 | 4,628 | 19.8 | 50 | 1862 | 0.22 | 2 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### jumpy | in-distribution | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 4,520 ± 119 | 100 | 1.60 | 63 | 2.2 | 10 | 927 | 2.05 | 23 |
| AS | 3,580 ± 424 | 100 | 0.81 | 220 | 2.2 | 10 | 1026 | 1.43 | 4 |
| Naive | 3,365 ± 1,202 | 100 | 0.18 | 1,177 | 27.2 | 50 | 1642 | 0.90 | 2 |
| Penny | 1,441 ± 512 | 100 | 0.12 | 825 | 16.5 | 50 | 2050 | 0.32 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### jumpy | in-distribution | arena
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 170 ± 146 | 83 | 0.16 | 50 | 1.2 | 7 | 58 | -1.64 | 24 |
| AS | 105 ± 99 | 83 | 0.09 | 95 | 1.0 | 11 | 100 | 0.35 | 4 |
| Naive | -741 ± 1,465 | 50 | -0.04 | 2,496 | 34.5 | 50 | 309 | -0.25 | 2 |
| Penny | 983 ± 520 | 100 | 0.08 | 773 | 16.1 | 50 | 1949 | 0.22 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### mixed | in-distribution | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 5,072 ± 370 | 100 | 1.91 | 28 | 2.4 | 10 | 1015 | 2.14 | 21 |
| AS | 5,068 ± 485 | 100 | 1.60 | 64 | 2.5 | 11 | 1074 | 1.95 | 4 |
| Naive | 3,752 ± 3,226 | 83 | 0.23 | 1,832 | 28.9 | 50 | 1674 | 1.07 | 2 |
| Penny | 1,710 ± 2,030 | 83 | 0.15 | 1,517 | 19.6 | 50 | 2053 | 0.58 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### mixed | in-distribution | arena
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 422 ± 143 | 100 | 0.36 | 47 | 1.4 | 8 | 106 | 1.66 | 22 |
| AS | 347 ± 156 | 100 | 0.25 | 73 | 1.4 | 11 | 135 | 1.29 | 4 |
| Naive | 150 ± 3,333 | 67 | 0.01 | 3,091 | 35.7 | 50 | 361 | 0.21 | 2 |
| Penny | 546 ± 2,420 | 67 | 0.07 | 1,781 | 18.9 | 50 | 1908 | 0.41 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### toxic | OOS-shifted | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 2,313 ± 278 | 100 | 1.01 | 51 | 1.9 | 9 | 858 | 1.17 | 26 |
| AS | 1,811 ± 410 | 100 | 0.66 | 100 | 2.2 | 8 | 954 | 0.86 | 4 |
| Naive | -7,547 ± 6,366 | 0 | -0.27 | 8,349 | 31.0 | 50 | 1518 | -0.43 | 2 |
| Penny | -8,523 ± 5,113 | 0 | -0.36 | 8,767 | 26.6 | 50 | 1642 | -0.60 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### toxic | OOS-shifted | arena
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 61 ± 142 | 83 | 0.06 | 116 | 0.9 | 7 | 140 | 0.43 | 23 |
| AS | -63 ± 115 | 50 | -0.03 | 173 | 1.2 | 7 | 274 | 0.26 | 3 |
| Naive | -7,330 ± 7,169 | 0 | -0.24 | 8,199 | 36.9 | 50 | 515 | -2.17 | 2 |
| Penny | -9,793 ± 5,489 | 0 | -0.43 | 9,920 | 25.6 | 50 | 1332 | -1.12 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### jumpy | OOS-shifted | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 2,241 ± 191 | 100 | 0.92 | 61 | 1.9 | 9 | 840 | 1.03 | 24 |
| AS | 730 ± 403 | 100 | 0.18 | 353 | 2.0 | 8 | 925 | 0.30 | 4 |
| Naive | -1,162 ± 1,450 | 17 | -0.06 | 2,690 | 28.6 | 50 | 1509 | -0.35 | 2 |
| Penny | -2,908 ± 1,370 | 0 | -0.17 | 3,292 | 22.5 | 50 | 1628 | -0.65 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### jumpy | OOS-shifted | arena
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 100 ± 112 | 83 | 0.09 | 113 | 1.4 | 6 | 105 | 0.46 | 30 |
| AS | -385 ± 218 | 0 | -0.20 | 421 | 1.0 | 7 | 209 | -0.76 | 4 |
| Naive | -2,242 ± 1,650 | 0 | -0.09 | 3,542 | 36.0 | 50 | 459 | -1.99 | 2 |
| Penny | -3,666 ± 1,121 | 0 | -0.23 | 3,916 | 21.0 | 50 | 1369 | -1.05 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### mixed | OOS-shifted | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 2,511 ± 209 | 100 | 1.18 | 50 | 1.9 | 9 | 867 | 1.18 | 30 |
| AS | 2,115 ± 392 | 100 | 0.77 | 110 | 2.1 | 8 | 951 | 0.91 | 4 |
| Naive | -1,173 ± 4,135 | 50 | -0.05 | 3,283 | 29.6 | 50 | 1538 | 0.02 | 2 |
| Penny | -2,430 ± 3,157 | 17 | -0.13 | 3,313 | 25.2 | 50 | 1649 | -0.16 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### mixed | OOS-shifted | arena
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 163 ± 166 | 83 | 0.17 | 70 | 0.9 | 6 | 131 | 0.61 | 28 |
| AS | 93 ± 192 | 83 | 0.09 | 132 | 1.1 | 7 | 230 | 0.37 | 5 |
| Naive | -2,203 ± 4,066 | 17 | -0.08 | 4,252 | 34.8 | 50 | 522 | -1.15 | 3 |
| Penny | -4,383 ± 2,626 | 0 | -0.26 | 4,724 | 23.5 | 50 | 1363 | -0.70 | 4 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

elapsed: 11.0s
