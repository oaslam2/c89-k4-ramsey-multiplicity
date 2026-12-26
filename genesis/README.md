# How much can one question resolve?

Vouch Labs · Genesis · December 26, 2026

[Play the puzzle and watch the film](https://genesis-one-question.oa236.chatgpt.site/) · [Read the follow-up across 65,536 synthetic tasks](followup/README.md)

Imagine that a machine accepts a blue sphere and rejects an orange cube. Does it care about color or shape? If you only get one more try, choose an object that forces the two explanations to disagree.

Our experiment asks a harder version of that question. Which test will settle the most decisions downstream? A question that splits the possible explanations evenly can leave most of the decisions unresolved.

## The result that changed our next experiment

On [6,144 synthetic tasks](question/README.md), our learned selector certified 76,030 of 147,456 decisions after one truthful answer per task. Maximum entropy certified 69,255. Exact expected coverage reached 77,577 and ran faster. A learner retrained from scratch reached 75,948. The small difference between the two learners is inconclusive.

The learner beat maximum entropy by 6,775 decisions overall. That includes 21,205 decisions that only the learner resolved and 14,430 that only maximum entropy resolved. Unresolved decisions are abstentions. The exercise assumes the true rule is among the candidates and the answers are noise-free.

In a [separate filing preparation study](filings/README.md), a simpler control also changed the interpretation. Genesis took about 43% less time than a general compiled counter. Retraining a matched control from scratch erased that apparent advantage. These results do not establish savings on customer workloads.

## Check the arithmetic

Download this branch and run these commands from the genesis directory with Python 3.10 or newer. All three scripts work offline using only the standard library.

```sh
python3 -IB question/verify.py
python3 -IB filings/recompute.py
python3 -IB followup/check.py
```

The [task counts](question/counts.jsonl.gz) and [timing ratios](filings/ratios.csv) let you check the published summaries. Vouch generated the runs and checked them internally. The files omit source inputs and the private engine, so they cannot independently reproduce training or validate the origin of the data. AI tools assisted with implementation and review.

We welcome an example where choosing the most informative question leaves a costly decision unresolved. Use synthetic examples only. Please keep customer records and credentials private.

[Try Vouch's separate record optimization demo](https://vouchinference.com/#try) · [Contact Vouch](mailto:owais@vouchapi.com?subject=Genesis%20workload)

This branch hosts the Genesis study separately from the mathematical work on the default branch. It makes no claim about that work.
