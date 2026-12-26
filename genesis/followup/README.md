# What held up over 32 rounds?

Vouch Labs · December 26, 2026 · Exploratory follow-up

[Try an illustrative puzzle and watch the film](https://genesis-one-question.oa236.chatgpt.site/)

The learner beat maximum entropy in every one of the 29 follow-up rounds. It beat a freshly trained learner in only 14, and the exact expected-coverage baseline in only one. The strongest result is about how we choose questions. We still lack consistent evidence that carrying past learning forward helped.

## Decisions certified after one question

| Measure | Initial study | Follow-up only | Combined |
|---|---:|---:|---:|
| Synthetic tasks | 6,144 | 59,392 | 65,536 |
| Possible decisions | 147,456 | 1,425,408 | 1,572,864 |
| Exact expected coverage | 77,577 | 743,367 | 820,944 |
| Genesis learner | 76,030 | 733,686 | 809,716 |
| Fresh learner | 75,948 | 732,337 | 808,285 |
| Maximum entropy | 69,255 | 669,463 | 738,718 |
| Random question | 59,546 | 568,307 | 627,853 |
| Before asking | 24,948 | 237,133 | 262,081 |

Source is [rounds.json](rounds.json). The combined numbers include the initial study once. Genesis gained 216,701 decisions and missed 145,703 compared with maximum entropy, for a net gain of 70,998. Unanswered decisions remain in the denominator. See the [original pilot](../question/README.md) for the test definition.

We continued the same learner and generated new synthetic tasks. Each round included familiar and held-out rule families. The policy could change only on validation before scoring. It changed three times across 32 rounds. These sequential rounds share a learning history. They cannot be counted as independent training replications. No foundation model ran or changed.

## Separate filing practice

Across the follow-up, both variants matched all required byte counts on 29 of 29 development layouts. Reusing previously fitted feature sets took 70 fitting attempts versus 300 starting fresh. This count excludes the cost of replay, feature extraction and serialization. Rows from a fixed public SEC-derived fixture recurred. The measure is search effort on this exercise. It gives no estimate of wall time, token savings or customer cost. The [older timing study](../filings/README.md) was a different experiment.

## Recount

Run `python3 -IB followup/check.py` from the genesis directory with Python 3.10 or newer. This compares per-round totals with the pilot, checks denominators and paired arithmetic, and counts wins. We replayed the selected decisions internally using a separate scalar checker. The published follow-up contains aggregate counts only. The generator, training data, internal receipts and implementation remain private. Independent replication remains open.
