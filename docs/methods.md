# Data collection

The study used Node.js 24 and Python 3.12. Commands run from the repository root.

```sh
npm ci
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
node collect.mjs 20
```

The collector writes labels and a chart to a timestamped directory. In the commands below, `RUN` stands for the directory name printed by the collector.

```sh
python policies.py runs/RUN
python metadata.py runs/RUN
python review.py runs/RUN
```

The metadata script selects ranks 3, 6, 7, 12 and 20. The apps at those ranks can change. Each run records retrieval errors and policy hashes in `events.jsonl`. Extracted texts and candidate sentences stay local.

## Evidence review

Trafilatura extracts the policy text. spaCy splits it into numbered sentences. Matching rules identify candidate passages in `review.csv`. The final classifications in [decisions.csv](../results/decisions.csv) reflect a separate review of the passages in context.

| Code | Interpretation |
|---|---|
| C | The policy describes the declared practice. |
| L | The review found no specific description. |
| U | The scope or meaning remains unclear. |
| D | The policy explicitly denies the same practice under comparable conditions. |

The support rate includes all four categories in the denominator. Nine [reverse checks](../results/context.csv) examine selected policy statements separately. Sentence numbers refer to the original text identified by its hash.

The analysis uses the original snapshot. A new collection requires a separate review. The report appendix is generated from the decisions, while the figures and narrative use fixed values.
