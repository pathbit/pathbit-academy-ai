# Evidence validity in RAG

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

A refund policy allowed 14 days until June. In July, the period became 30 days. Retrieving both versions and asking the model to choose hands it a business rule that can be applied before context assembly.

## Required software

Install [Python 3.10 or later](https://www.python.org/downloads/). The CLI uses the standard library and works offline. On Windows, use `py -3` instead of `python3`.

## Give sources and revisions separate identities

`source` identifies the policy across time. `revision` identifies a version that can be cited. The reference date comes from the use case, such as a purchase date, because a historical question may require a retired revision. Ingestion time records when the system saw a file and answers a different question.

## Make the transition a testable boundary

Use the interval `[valid_from, valid_until)`. Its start is included and its end is excluded. On July 1 only the new revision is active. A gap returns no evidence. Overlapping revisions invalidate the batch so indexing order cannot decide which policy applies.

## The date in the question selects the deadline

Imagine a ticket opened on June 30 and reviewed on July 1. The lab receives the date that the question refers to. On June 30 the active revision still says 14 days. On July 1 it says 30. The date the document entered the index is a separate fact. Keep the reference date and revision ID when you need to reproduce why an answer cited that deadline.

## Show-Me-The-Code

### Option 1. Run from the lab guide

[Lab guide](../README.en.md)

June 30 returns `refund-v1`. July 1 returns `refund-v2`. A date before the revisions returns an empty `evidence` list.

### Option 2. Check the isolated case

Run from the repository root.

```bash
python3 -m unittest discover -s tests -p test_evidence_delivery.py -k temporal
```

[Lab source](../src/main.py) · [Automated tests](../../tests/test_evidence_delivery.py) · [Optional notebook](../notebooks/vigencia_de_evidencias.en.ipynb)

### How to verify the result

The test moves the earlier revision’s end to July 2. The selector must exit with code 2 and leave standard output empty. A service with hour-level precision should use timezone-aware instants and define how it obtains the reference date.

## References and next steps

[Previous chapter](../../0017_abstencao_por_evidencia/article/ARTICLE.en.md) · [Python datetime](https://docs.python.org/3/library/datetime.html#datetime.date.fromisoformat) · [Continue in the series catalog](../../README.en.md)

Next article · [Scope-aware evidence retrieval](../../0019_recuperacao_por_escopo/article/ARTICLE.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
