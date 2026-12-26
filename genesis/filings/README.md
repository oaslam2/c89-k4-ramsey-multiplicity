# Does memory make prompt preparation faster?

Vouch Research · Genesis · December 26, 2026

Genesis used about 43% less time than a general compiled counter in our filing replay. The strongest control started from scratch with the same training examples and was slightly faster in both blocks. The timing intervals leave that difference unresolved.

## Median wall time saved by Genesis

Positive values favor Genesis. Brackets show 95% paired bootstrap intervals. Each column covers 320 requests.

| Comparison | Block A | Block B |
|---|---:|---:|
| Matched retrain from scratch | −0.75% [−2.47, +0.72] | −0.73% [−4.21, +1.07] |
| Hand simplification of the learned rule | +1.93% [−3.04, +4.58] | −1.60% [−8.12, +1.88] |
| General compiled counter | +43.34% [+41.12, +44.74] | +43.05% [+42.45, +44.99] |
| Template cache | +44.75% [+43.30, +45.73] | +44.17% [+43.38, +47.85] |
| Linear regression with the same examples | +47.17% [+45.77, +47.58] | +46.47% [+44.15, +48.53] |

## Recompute the comparison

Run `python3 -IB recompute.py` with Python 3.10 or newer. The script uses the standard library and reads [ratios.csv](ratios.csv). It also reports CPU time.

Each row contains Genesis time divided by each control's time in the same repeat. For each comparison, take the median of `100 × (1 − ratio)` across 15 repeats. We resample repeat indices together within a block 20,000 times and report the 2.5th and 97.5th percentiles. These intervals describe repeat variability on one machine.

## What we measured

We replayed local prompt preparation for 160 table layouts at four batch sizes using public SEC-derived data. Both blocks came from the same quarter and reused previously examined inputs. Training, loading and model generation were outside the clock. The matched retrain recovered the same rule before timing began.

The files reproduce the timing arithmetic only. Repeating the underlying experiment or checking response correctness requires separate evidence. This exploratory result does not establish an advantage from inherited knowledge, customer savings or faster model inference.
