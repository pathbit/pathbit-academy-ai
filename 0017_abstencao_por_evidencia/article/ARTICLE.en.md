# Abstaining in RAG when evidence is missing

[Português (Brasil)](ARTICLE.md) · [Español](ARTICLE.es.md)

Consider the question “Where do I request a refund, and what is the deadline?” Two highly ranked results might describe the support portal and leave the deadline unanswered. This lab tests a coverage rule that decides whether the evidence is sufficient to start generation. If part of the evidence is missing, the application can ask for the missing detail, explain the limitation, or route the question to a person.

## Required software

[Python 3.10+](https://www.python.org/downloads/)

[Lab setup and dependencies](../README.en.md)

## Define what the query needs to cover

The [case set](../data/cases.json) configures one intent, `refund`, with two required facets, `procedure` and `deadline`. Each passage has topic labels and a retrieval score simulated in the fixture. The rule keeps passages at or above the threshold, collects their covered facets, and compares the set against the intent requirements. Repeated passages about the procedure count once toward `procedure` and leave `deadline` missing.

The report returns `eligible_to_answer` when all requirements appear and `abstained` when evidence is missing or the intent is out of scope. If evidence is missing, `missing_facets` identifies which parts the interface can ask about. This exercise runs the decision before generation. Once a response is generated, the application can validate its citations against the context it actually sent, as in [lab 0014](../../0014_citacoes_verificaveis/README.en.md).

## Measure the cost of the threshold

Each case has an independent `answerable` judgment indicating whether the available passages support an answer. This label is used only during evaluation. Coverage is the share of queries eligible for generation. The false-admission rate divides the number of eligible but unsupported cases by the number of eligible cases. When the rule rejects every case, the rate is undefined and the JSON uses `null`. This comparison applies the risk–coverage reasoning from selective classification to a teaching rule for RAG. [El-Yaniv and Wiener, 2010](https://jmlr.org/papers/v11/el-yaniv10a.html)

| Similarity threshold | Eligible / queries | False admissions / eligible |
| --- | --- | --- |
| 0.60 | 4 / 6 | 2 / 4 |
| 0.80 | 3 / 6 | 1 / 3 |
| 0.95 | 0 / 6 | Undefined |

## Investigate what the rule lets through

The `weak-overlap` case retrieves a shipping estimate with a low score. A threshold of 0.80 excludes it. The `outdated-policy` case retrieves an archived deadline, covers both labels, and passes that same threshold. The similarity score describes closeness to the query. Assessing the source's validity period and authority requires separate data.

Use the [quick start](../README.en.md) to compare thresholds. For a product, start with a representative set of labeled questions and track which groups remain unanswered. Evaluate the chosen threshold on cases you did not use to select it. Repeat the evaluation when the retriever or corpus changes.

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](../README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Compare coverage at the three thresholds and inspect the archived policy that still passes. [notebook](../notebooks/abstencao_por_evidencia.en.ipynb)

### How to verify the result

At threshold 0.80, three of six cases are eligible and an archived policy passes incorrectly. At 0.95 all cases are rejected and the rate among eligible cases is undefined. Observe the effect on coverage and evidence validity.

[Test source](../../tests/test_rag_labs.py)

Run from the repository root.

```bash
python3 -m unittest discover -s tests -p test_rag_labs.py -k test_abstention_threshold
```

Next article · [Evidence validity in RAG](../../0018_vigencia_de_evidencias/article/ARTICLE.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
