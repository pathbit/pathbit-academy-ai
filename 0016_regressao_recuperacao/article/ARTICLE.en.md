# Detect RAG retrieval regressions by query group

[Português (Brasil)](ARTICLE.md) · [Español](ARTICLE.es.md)

A ranking change improves retrieval for invoices and tutorials. It also pushes the archive key recovery procedure out of the first two results. A team that checks only the average sees an improvement and ships the candidate. This lab compares the same rankings by query group and makes the regression visible to CI.

## Required software

[Python 3.10+](https://www.python.org/downloads/)

[Lab setup and dependencies](../README.en.md)

## Compare the same queries

The [judgment set](../data/queries.json) lists the ID and group of each query and the documents deemed relevant. The [baseline](../data/baseline.json) and [candidate](../data/candidate.json) provide ranked document IDs for those same queries. A query that ran and returned zero hits has an empty list. If an entire query is missing from a run, the evaluator rejects the incomplete comparison.

Use the same corpus snapshot and freeze relevance judgments to isolate a ranking change. If the change also affects ingestion, use comparable judgments across versions and diagnose missing documents separately from low-ranked results. Record the configuration version used to produce each ranking.

## Calculate two metrics at the same cutoff

- **Recall@k** measures the fraction of relevant documents found within the first `k` results. If one of two relevant documents appears inside the cutoff, Recall@k is 0.5.
- **RR@k** is the inverse of the rank of the first relevant document within the cutoff. A first hit at rank two is worth 0.5. With no hit the score is zero. **MRR@k** averages RR@k over queries. [Recall@k](https://ir-measur.es/en/latest/measures.html#r) · [Reciprocal Rank](https://ir-measur.es/en/latest/measures.html#rr)

For `lost-keys`, the baseline puts both relevant documents at the top. The candidate places them third and fourth. At `k = 4`, recall equals 1 for both runs, while the candidate has an RR of 1/3. Together the metrics show whether the documents appeared and how soon the first one showed up.

## Include the critical group in the decision

At `k = 2`, both overall metrics rise from 0.50 to 0.75. In the `urgent` group, both fall from 1 to 0. The CLI reports `decision: hold` by default so you can inspect the JSON. With `--enforce`, that decision returns exit code 1. Invalid input returns code 2. The [quick start](../README.en.md) reproduces all three outcomes.

Choose `k` based on the product's retrieval limit. If the generator receives at most two chunks, studying only `k = 10` would hide losses from the context it actually receives. The global average in this example gives each query the same weight, and the urgent group has one query. For a release decision, collect representative cases per group, review relevance judgments, and investigate differences per query.

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](../README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Compare the overall mean with the urgent group at the same cutoff. [notebook](../notebooks/regressao_recuperacao.en.ipynb)

### How to verify the result

At cutoff 2, the mean rises from 0.50 to 0.75 and the urgent group drops to zero. With `--enforce`, the command must exit with code 1. This shows why approval also depends on the critical group.

[Test source](../../tests/test_rag_labs.py)

Run from the repository root.

```bash
python3 -m unittest discover -s tests -p test_rag_labs.py -k test_retrieval_
```

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
