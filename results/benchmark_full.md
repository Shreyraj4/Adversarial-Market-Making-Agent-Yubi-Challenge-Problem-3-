# Benchmark (full); steps/episode=10000, seeds=1000..1019

### calm | in-distribution | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 10,332 ± 198 | 100 | 2.11 | 12 | 2.2 | 11 | 1972 | 2.22 | 20 |
| AS | 10,509 ± 206 | 100 | 2.10 | 27 | 2.3 | 11 | 2053 | 2.14 | 3 |
| Naive | 10,361 ± 698 | 100 | 0.40 | 772 | 25.8 | 50 | 3211 | 1.35 | 2 |
| Penny | 6,146 ± 588 | 100 | 0.40 | 415 | 15.6 | 50 | 4046 | 0.63 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### calm | in-distribution | arena
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 507 ± 108 | 95 | 0.28 | 58 | 1.3 | 9 | 119 | 1.82 | 22 |
| AS | 465 ± 81 | 100 | 0.27 | 43 | 1.1 | 9 | 118 | 1.63 | 3 |
| Naive | 1,582 ± 994 | 75 | 0.05 | 2,063 | 31.4 | 50 | 564 | 0.87 | 2 |
| Penny | 4,916 ± 538 | 100 | 0.32 | 467 | 15.4 | 50 | 3846 | 0.53 | 2 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### ABLATION calm | in-distribution | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 10,332 ± 198 | 100 | 2.11 | 12 | 2.2 | 11 | 1972 | 2.22 | 19 |
| -flow | 10,469 ± 187 | 100 | 2.16 | 12 | 2.3 | 11 | 2042 | 2.18 | 19 |
| -toxicity | 10,378 ± 177 | 100 | 2.11 | 12 | 2.3 | 11 | 1975 | 2.20 | 19 |
| -markout | 10,320 ± 194 | 100 | 2.11 | 12 | 2.2 | 11 | 1973 | 2.22 | 20 |
| -killswitch | 10,332 ± 198 | 100 | 2.11 | 12 | 2.2 | 11 | 1972 | 2.22 | 19 |
| shift-mode | 10,145 ± 191 | 100 | 2.15 | 11 | 2.2 | 15 | 2058 | 2.09 | 18 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### toxic | in-distribution | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 9,427 ± 182 | 100 | 1.83 | 32 | 2.3 | 13 | 1937 | 2.12 | 16 |
| AS | 9,577 ± 210 | 100 | 1.71 | 69 | 2.5 | 11 | 2096 | 1.96 | 3 |
| Naive | -2,074 ± 3,187 | 45 | -0.03 | 6,434 | 30.2 | 50 | 3271 | 0.88 | 2 |
| Penny | -4,020 ± 2,069 | 20 | -0.11 | 5,763 | 19.4 | 50 | 4046 | 0.37 | 2 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### toxic | in-distribution | arena
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 224 ± 105 | 85 | 0.10 | 173 | 1.6 | 9 | 211 | 1.37 | 23 |
| AS | 239 ± 93 | 85 | 0.10 | 166 | 1.6 | 13 | 296 | 1.07 | 3 |
| Naive | -9,055 ± 3,233 | 15 | -0.18 | 10,244 | 36.3 | 50 | 673 | -0.64 | 2 |
| Penny | -5,768 ± 2,249 | 15 | -0.17 | 6,965 | 19.3 | 50 | 3714 | 0.22 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### ABLATION toxic | in-distribution | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 9,427 ± 182 | 100 | 1.83 | 32 | 2.3 | 13 | 1937 | 2.12 | 20 |
| -flow | 9,636 ± 171 | 100 | 1.80 | 43 | 2.5 | 13 | 2094 | 2.01 | 20 |
| -toxicity | 9,503 ± 184 | 100 | 1.83 | 32 | 2.3 | 13 | 1946 | 2.09 | 21 |
| -markout | 9,431 ± 184 | 100 | 1.83 | 32 | 2.3 | 13 | 1938 | 2.12 | 21 |
| -killswitch | 9,427 ± 182 | 100 | 1.83 | 32 | 2.3 | 13 | 1937 | 2.12 | 19 |
| shift-mode | 8,920 ± 211 | 100 | 1.88 | 30 | 2.2 | 18 | 2148 | 1.80 | 21 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### jumpy | in-distribution | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 9,169 ± 219 | 100 | 1.65 | 66 | 2.2 | 13 | 1869 | 2.03 | 21 |
| AS | 7,232 ± 392 | 100 | 0.84 | 236 | 2.2 | 11 | 2069 | 1.41 | 3 |
| Naive | 7,115 ± 1,189 | 100 | 0.20 | 1,665 | 26.8 | 50 | 3288 | 0.87 | 2 |
| Penny | 2,756 ± 702 | 95 | 0.13 | 1,054 | 16.5 | 50 | 4096 | 0.24 | 2 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### jumpy | in-distribution | arena
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 226 ± 135 | 75 | 0.09 | 173 | 2.1 | 9 | 70 | 0.31 | 22 |
| AS | 115 ± 160 | 65 | 0.05 | 244 | 1.1 | 9 | 244 | 0.06 | 4 |
| Naive | -284 ± 1,511 | 65 | -0.00 | 3,649 | 32.7 | 50 | 651 | -0.28 | 2 |
| Penny | 1,479 ± 676 | 85 | 0.07 | 1,297 | 16.0 | 50 | 3886 | 0.13 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### ABLATION jumpy | in-distribution | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 9,169 ± 219 | 100 | 1.65 | 66 | 2.2 | 13 | 1869 | 2.03 | 20 |
| -flow | 9,206 ± 230 | 100 | 1.53 | 79 | 2.4 | 13 | 2029 | 1.88 | 22 |
| -toxicity | 9,218 ± 218 | 100 | 1.65 | 67 | 2.2 | 13 | 1876 | 2.01 | 18 |
| -markout | 9,142 ± 226 | 100 | 1.66 | 66 | 2.2 | 13 | 1867 | 2.03 | 18 |
| -killswitch | 9,169 ± 219 | 100 | 1.65 | 66 | 2.2 | 13 | 1869 | 2.03 | 21 |
| shift-mode | 8,416 ± 228 | 100 | 1.59 | 63 | 2.1 | 18 | 2069 | 1.68 | 19 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### ignition | in-distribution | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 10,905 ± 204 | 100 | 2.01 | 21 | 2.4 | 14 | 2079 | 2.16 | 20 |
| AS | 11,098 ± 211 | 100 | 1.89 | 43 | 2.5 | 11 | 2143 | 2.06 | 3 |
| Naive | 11,510 ± 1,151 | 100 | 0.38 | 1,025 | 29.3 | 50 | 3390 | 1.33 | 2 |
| Penny | 8,062 ± 768 | 100 | 0.38 | 638 | 19.3 | 50 | 4165 | 0.76 | 2 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### ignition | in-distribution | arena
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 892 ± 118 | 100 | 0.37 | 51 | 1.5 | 10 | 227 | 1.71 | 27 |
| AS | 995 ± 86 | 100 | 0.37 | 47 | 1.5 | 11 | 268 | 1.58 | 4 |
| Naive | 1,399 ± 1,277 | 70 | 0.04 | 2,526 | 35.6 | 50 | 729 | 0.90 | 2 |
| Penny | 5,729 ± 720 | 100 | 0.29 | 759 | 18.7 | 50 | 3891 | 0.59 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### ABLATION ignition | in-distribution | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 10,905 ± 204 | 100 | 2.01 | 21 | 2.4 | 14 | 2079 | 2.16 | 20 |
| -flow | 11,076 ± 189 | 100 | 1.96 | 22 | 2.5 | 15 | 2137 | 2.12 | 20 |
| -toxicity | 11,053 ± 222 | 100 | 1.99 | 21 | 2.4 | 14 | 2087 | 2.12 | 19 |
| -markout | 10,900 ± 203 | 100 | 2.01 | 21 | 2.4 | 14 | 2079 | 2.16 | 19 |
| -killswitch | 10,905 ± 204 | 100 | 2.01 | 21 | 2.4 | 14 | 2079 | 2.16 | 20 |
| shift-mode | 10,834 ± 208 | 100 | 1.97 | 28 | 2.4 | 40 | 2141 | 2.07 | 19 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### mixed | in-distribution | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 9,899 ± 172 | 100 | 1.89 | 30 | 2.3 | 13 | 2006 | 2.12 | 21 |
| AS | 9,849 ± 217 | 100 | 1.59 | 83 | 2.4 | 11 | 2118 | 1.95 | 3 |
| Naive | 2,807 ± 2,221 | 75 | 0.08 | 4,189 | 29.9 | 50 | 3314 | 1.09 | 2 |
| Penny | 794 ± 1,700 | 65 | 0.05 | 3,291 | 19.5 | 50 | 4088 | 0.57 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### mixed | in-distribution | arena
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 479 ± 113 | 100 | 0.20 | 145 | 1.8 | 9 | 182 | 1.41 | 24 |
| AS | 607 ± 150 | 100 | 0.22 | 128 | 1.5 | 10 | 302 | 1.32 | 4 |
| Naive | -4,877 ± 2,278 | 20 | -0.11 | 7,284 | 35.8 | 50 | 705 | 0.12 | 2 |
| Penny | -1,272 ± 1,651 | 50 | -0.03 | 3,899 | 19.1 | 50 | 3787 | 0.40 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### ABLATION mixed | in-distribution | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 9,899 ± 172 | 100 | 1.89 | 30 | 2.3 | 13 | 2006 | 2.12 | 22 |
| -flow | 10,102 ± 189 | 100 | 1.80 | 35 | 2.4 | 13 | 2101 | 2.06 | 22 |
| -toxicity | 9,972 ± 179 | 100 | 1.87 | 32 | 2.4 | 13 | 2011 | 2.08 | 20 |
| -markout | 9,901 ± 173 | 100 | 1.89 | 30 | 2.3 | 13 | 2007 | 2.12 | 20 |
| -killswitch | 9,899 ± 172 | 100 | 1.89 | 30 | 2.3 | 13 | 2006 | 2.12 | 21 |
| shift-mode | 9,597 ± 217 | 100 | 1.88 | 30 | 2.3 | 18 | 2105 | 1.94 | 21 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### calm | OOS-shifted | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 4,961 ± 161 | 100 | 1.17 | 41 | 1.9 | 17 | 1684 | 1.21 | 22 |
| AS | 4,721 ± 194 | 100 | 1.04 | 64 | 2.0 | 8 | 1794 | 1.06 | 4 |
| Naive | 3,554 ± 1,133 | 90 | 0.10 | 1,960 | 26.4 | 50 | 2848 | 0.49 | 2 |
| Penny | 378 ± 942 | 45 | 0.02 | 1,917 | 19.9 | 50 | 3118 | 0.07 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### calm | OOS-shifted | arena
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 264 ± 60 | 100 | 0.16 | 66 | 0.8 | 7 | 166 | 0.66 | 31 |
| AS | 246 ± 71 | 100 | 0.14 | 66 | 0.8 | 7 | 241 | 0.39 | 4 |
| Naive | -1,075 ± 1,437 | 45 | -0.02 | 3,851 | 31.8 | 50 | 752 | -0.68 | 3 |
| Penny | -1,560 ± 902 | 35 | -0.06 | 2,804 | 18.5 | 50 | 2670 | -0.21 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### ABLATION calm | OOS-shifted | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 4,961 ± 161 | 100 | 1.17 | 41 | 1.9 | 17 | 1684 | 1.21 | 21 |
| -flow | 4,878 ± 202 | 100 | 1.11 | 46 | 2.0 | 17 | 1777 | 1.12 | 22 |
| -toxicity | 4,851 ± 162 | 100 | 1.13 | 46 | 1.9 | 17 | 1691 | 1.16 | 22 |
| -markout | 4,984 ± 158 | 100 | 1.18 | 42 | 1.8 | 17 | 1691 | 1.21 | 21 |
| -killswitch | 4,961 ± 161 | 100 | 1.17 | 41 | 1.9 | 17 | 1684 | 1.21 | 22 |
| shift-mode | 3,617 ± 209 | 100 | 0.88 | 59 | 1.8 | 18 | 1817 | 0.82 | 22 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### toxic | OOS-shifted | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 4,553 ± 151 | 100 | 1.03 | 47 | 1.9 | 17 | 1730 | 1.09 | 24 |
| AS | 3,659 ± 169 | 100 | 0.72 | 114 | 2.2 | 9 | 1910 | 0.81 | 4 |
| Naive | -12,882 ± 3,019 | 0 | -0.25 | 13,627 | 30.6 | 50 | 3094 | -0.44 | 2 |
| Penny | -15,119 ± 2,537 | 0 | -0.35 | 15,339 | 25.7 | 50 | 3342 | -0.67 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### toxic | OOS-shifted | arena
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 116 ± 65 | 85 | 0.06 | 137 | 1.0 | 7 | 285 | 0.51 | 24 |
| AS | -179 ± 97 | 25 | -0.06 | 328 | 1.2 | 7 | 530 | 0.18 | 4 |
| Naive | -14,377 ± 3,070 | 0 | -0.25 | 14,846 | 35.4 | 50 | 1033 | -2.12 | 2 |
| Penny | -17,614 ± 2,596 | 0 | -0.42 | 17,694 | 24.8 | 50 | 2713 | -1.16 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### ABLATION toxic | OOS-shifted | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 4,553 ± 151 | 100 | 1.03 | 47 | 1.9 | 17 | 1730 | 1.09 | 26 |
| -flow | 3,989 ± 171 | 100 | 0.84 | 73 | 2.1 | 17 | 1890 | 0.90 | 22 |
| -toxicity | 4,407 ± 137 | 100 | 0.97 | 52 | 2.0 | 17 | 1742 | 1.03 | 23 |
| -markout | 4,551 ± 155 | 100 | 1.03 | 48 | 1.9 | 17 | 1735 | 1.09 | 24 |
| -killswitch | 4,553 ± 151 | 100 | 1.03 | 47 | 1.9 | 17 | 1730 | 1.09 | 26 |
| shift-mode | 2,062 ± 228 | 100 | 0.45 | 115 | 1.9 | 28 | 1970 | 0.46 | 27 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### jumpy | OOS-shifted | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 4,359 ± 155 | 100 | 0.93 | 80 | 1.9 | 17 | 1661 | 1.01 | 27 |
| AS | 1,630 ± 367 | 95 | 0.22 | 484 | 2.0 | 9 | 1843 | 0.34 | 4 |
| Naive | -2,498 ± 1,796 | 30 | -0.05 | 4,879 | 28.0 | 50 | 3053 | -0.43 | 2 |
| Penny | -5,854 ± 1,270 | 5 | -0.16 | 6,415 | 21.9 | 50 | 3299 | -0.76 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### jumpy | OOS-shifted | arena
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 198 ± 69 | 90 | 0.10 | 121 | 1.0 | 7 | 200 | 0.40 | 29 |
| AS | -728 ± 175 | 5 | -0.17 | 786 | 0.9 | 7 | 413 | -0.70 | 4 |
| Naive | -4,565 ± 1,970 | 20 | -0.09 | 6,859 | 33.7 | 50 | 934 | -2.08 | 2 |
| Penny | -7,827 ± 1,226 | 0 | -0.23 | 8,064 | 20.5 | 50 | 2780 | -1.15 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### ABLATION jumpy | OOS-shifted | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 4,359 ± 155 | 100 | 0.93 | 80 | 1.9 | 17 | 1661 | 1.01 | 24 |
| -flow | 3,872 ± 187 | 100 | 0.76 | 93 | 2.1 | 17 | 1803 | 0.82 | 23 |
| -toxicity | 4,220 ± 149 | 100 | 0.88 | 80 | 1.9 | 17 | 1669 | 0.96 | 21 |
| -markout | 4,363 ± 170 | 100 | 0.93 | 81 | 1.9 | 17 | 1669 | 1.01 | 24 |
| -killswitch | 4,359 ± 155 | 100 | 0.93 | 80 | 1.9 | 17 | 1661 | 1.01 | 23 |
| shift-mode | 2,012 ± 207 | 100 | 0.42 | 134 | 1.8 | 28 | 1856 | 0.42 | 23 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### ignition | OOS-shifted | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 5,162 ± 150 | 100 | 1.11 | 40 | 2.0 | 17 | 1803 | 1.11 | 29 |
| AS | 4,768 ± 158 | 100 | 0.95 | 79 | 2.1 | 9 | 1908 | 0.95 | 4 |
| Naive | 2,344 ± 1,361 | 80 | 0.06 | 2,558 | 29.4 | 50 | 3160 | 0.26 | 2 |
| Penny | -121 ± 1,049 | 50 | -0.00 | 2,695 | 24.1 | 50 | 3392 | -0.04 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### ignition | OOS-shifted | arena
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 379 ± 93 | 95 | 0.19 | 73 | 1.0 | 7 | 279 | 0.54 | 30 |
| AS | 418 ± 82 | 100 | 0.17 | 97 | 1.1 | 8 | 432 | 0.35 | 4 |
| Naive | -1,775 ± 1,331 | 25 | -0.04 | 4,566 | 34.8 | 50 | 1057 | -0.81 | 2 |
| Penny | -3,271 ± 1,057 | 5 | -0.10 | 4,461 | 22.7 | 50 | 2840 | -0.45 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### ABLATION ignition | OOS-shifted | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 5,162 ± 150 | 100 | 1.11 | 40 | 2.0 | 17 | 1803 | 1.11 | 24 |
| -flow | 5,068 ± 156 | 100 | 1.05 | 46 | 2.1 | 17 | 1889 | 1.04 | 23 |
| -toxicity | 4,963 ± 137 | 100 | 1.06 | 47 | 2.0 | 17 | 1810 | 1.04 | 22 |
| -markout | 5,159 ± 152 | 100 | 1.11 | 40 | 2.0 | 17 | 1809 | 1.10 | 23 |
| -killswitch | 5,162 ± 150 | 100 | 1.11 | 40 | 2.0 | 17 | 1803 | 1.11 | 21 |
| shift-mode | 4,102 ± 194 | 100 | 0.91 | 68 | 2.0 | 28 | 1898 | 0.83 | 22 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### mixed | OOS-shifted | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 4,689 ± 140 | 100 | 1.04 | 43 | 1.9 | 17 | 1750 | 1.08 | 25 |
| AS | 3,887 ± 189 | 100 | 0.73 | 121 | 2.1 | 8 | 1879 | 0.82 | 4 |
| Naive | -6,630 ± 2,576 | 10 | -0.13 | 8,369 | 30.4 | 50 | 3052 | -0.01 | 2 |
| Penny | -8,517 ± 2,115 | 0 | -0.21 | 9,139 | 25.0 | 50 | 3302 | -0.25 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### mixed | OOS-shifted | arena
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 248 ± 91 | 90 | 0.12 | 125 | 1.0 | 7 | 288 | 0.63 | 24 |
| AS | 15 ± 113 | 50 | 0.01 | 217 | 1.1 | 8 | 473 | 0.19 | 4 |
| Naive | -10,146 ± 2,497 | 0 | -0.19 | 11,249 | 36.2 | 50 | 981 | -1.44 | 2 |
| Penny | -11,300 ± 2,126 | 0 | -0.29 | 11,612 | 23.9 | 50 | 2711 | -0.69 | 3 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

### ABLATION mixed | OOS-shifted | solo
| agent | PnL (mean ± 95% CI) | win% | Sharpe/blk | max DD | mean abs inv | max abs inv | fills | markout/lot | p99 µs |
|---|---|---|---|---|---|---|---|---|---|
| Adaptive | 4,689 ± 140 | 100 | 1.04 | 43 | 1.9 | 17 | 1750 | 1.08 | 23 |
| -flow | 4,522 ± 169 | 100 | 0.92 | 64 | 2.1 | 17 | 1864 | 0.98 | 21 |
| -toxicity | 4,489 ± 143 | 100 | 0.98 | 49 | 2.0 | 17 | 1759 | 1.01 | 21 |
| -markout | 4,702 ± 146 | 100 | 1.04 | 46 | 1.9 | 17 | 1759 | 1.07 | 19 |
| -killswitch | 4,689 ± 140 | 100 | 1.04 | 43 | 1.9 | 17 | 1750 | 1.08 | 22 |
| shift-mode | 3,259 ± 215 | 100 | 0.72 | 75 | 1.9 | 28 | 1893 | 0.70 | 21 |

venue audit counters (must be 0): {'overfill': 0, 'order_oversize': 0, 'pos_breach': 0}

elapsed: 245.8s
