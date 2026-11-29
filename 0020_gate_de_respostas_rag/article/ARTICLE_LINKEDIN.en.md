# Release gates for RAG answers

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0020_gate_de_respostas_rag/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0020_gate_de_respostas_rag/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0020_gate_de_respostas_rag/article/ARTICLE_LINKEDIN.es.md)

A candidate answers quickly and still cites an expired policy. Another answers a question whose source the team cannot read. A release check has to hold both cases and expose results that were never recorded.

## Required software

Install [Python 3.10 or later](https://www.python.org/downloads/). The CLI uses the standard library and works offline. On Windows, use `py -3` instead of `python3`.

## Label scenarios and decisions

Declare whether each case should answer or abstain. An answer must cite all required sources inside the allowed set. The lab compares decisions and revision IDs in recorded outputs. A missing result fails the corresponding evaluation case.

## Use the exit status to hold a release

All three lab cases are required. The gate exits with code 1 when any fails and 2 on invalid input. Keep the labels and corpus version with each candidate run. Assess semantic support separately by reviewing claims against evidence.

## Start with the case ID in the report

For `active-policy`, the candidate correctly chose `answer` and cited `refund-v1`. The case requires `refund-v2`. An allowed source alone would also be insufficient if it omitted the required revision. In `support-procedure`, `faq` can supplement the answer when `portal-guide` is present. These failures lead to different investigations when reviewing the candidate.

## Show-Me-The-Code

### Option 1. Run from the lab guide

[Lab guide](https://github.com/pathbit/pathbit-academy-ai/blob/master/0020_gate_de_respostas_rag/README.en.md)

The default candidate passes 3 of 3. The second returns `hold`. The report flags a stale revision, an incorrect decision with an out-of-scope source, and a missing result.

### Option 2. Check the isolated case

Run this test from the repository root.

```bash
python3 -m unittest discover -s tests -p test_evidence_delivery.py -k release
```

[Automated tests](https://github.com/pathbit/pathbit-academy-ai/blob/master/tests/test_evidence_delivery.py)

### How to verify the result

Try a candidate that omits a case and another with a duplicate ID. The first holds the release for missing evidence. The second is rejected as invalid input. These results measure the decision and source contract.

[Full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0020_gate_de_respostas_rag/article/ARTICLE.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
