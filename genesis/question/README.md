# How much can one question resolve?

Vouch tested a learned question selector on 6,144 synthetic tasks. Each task gave every selector the same observations and a choice of eight questions. An oracle answered one chosen question truthfully. The selector could then certify any of 24 separate decisions on which every remaining explanation agreed. The other decisions stayed unanswered.

| Selector | Certified decisions out of 147,456 |
| --- | ---: |
| Exact expected coverage | 77,577 |
| Selected learner | 76,030 |
| Learner retrained from scratch each round | 75,948 |
| Maximum entropy | 69,255 |
| Random question | 59,546 |
| Before asking | 24,948 |

The selected learner resolved 6,775 more decisions than maximum entropy. That net gain includes 21,205 individual gains and 14,430 losses. The exact baseline resolved 1,547 more than the learner. It also ran faster in our internal measurement. The 82-decision gap between the selected learner and a fresh learner is inconclusive. The approximate paired interval for that difference spans zero.

## What the test covers

Three rounds contributed 1,024 new tasks from familiar rule families and 1,024 tasks from held-out rule families each. A validation check selected the policy before each round's audit tasks were generated. The first round changed the research policy. The next two kept it. The test used synthetic, noiseless binary decisions with the true explanation always included. Those assumptions guarantee the preservation of earlier unanimous decisions. Coverage measures how many answers could be certified. The learner abstained on the other 71,426.

The exact rule maximizes expected coverage under a uniform prior over consistent hypotheses. The entropy rule maximizes the uncertainty of the question's answer. The two objectives can favor different questions. This small experiment establishes neither a benefit from inherited learning nor an advantage over exact search. It is separate from historical Genesis Challenger results. It used no language model or customer data.

## Recount the results

Run `python3 verify.py` in this folder. The verifier checks the ordering and range of all records, recounts certified decisions and paired changes, and compares the results with `summary.json`. It uses only the Python standard library. We calculated descriptive intervals as the mean paired difference per task plus or minus 1.96 standard errors. They treat tasks as independent conditional on the observed policies and omit variability from training new policies.

Each line of the decompressed `counts.jsonl.gz` is an array. The first three entries identify the round, test split and task index. The next six count certified answers before asking, with maximum entropy, with the selected learner, with exact search, with the reset learner and with a random question. The last five count newly certified answers for the selected learner relative to each of the other methods, in the same order.

The public counts let you audit our arithmetic. The original task generation, trained parameters, inputs and implementation remain private. This release alone cannot establish the source of the observations or reproduce the underlying experiment.

Source for the table and paired comparisons is the accompanying redacted task file. Vouch generated and reviewed the data internally.
