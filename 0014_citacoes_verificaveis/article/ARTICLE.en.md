# Verifiable citations in RAG answers

[Português (Brasil)](ARTICLE.md) · [Español](ARTICLE.es.md)

A support assistant can cite the correct policy with altered wording or reference a source omitted from the context. The verifier receives the actual input envelope and a set of claims with citations. It reports which evidence can be verified against that input.

## Required software

[Python 3.10+](https://www.python.org/downloads/)

[Lab setup and dependencies](../README.en.md)

## Check the source and excerpt

Each claim needs at least one citation containing `source_id` and `quote`. The identifier must match a passage's `id`, and the quote must occur literally in the passage. Duplicate IDs make the source ambiguous and are rejected.

When any citation fails, the output uses `abstained`, returns an empty list of claims, and preserves diagnostic reasons. The interface can show an abstention response, and the team can distinguish a source error from an excerpt error.

| Case | Result |
| --- | --- |
| Identifier and excerpt match the context | `citations_verified` |
| A word in the citation was changed | `quote_not_found` |
| The ID exists only in the index, outside the context | `unknown_source` |
| The claim has no citations | `missing_citation` |

## Separate provenance from semantic support

The `unsupported-claim` case attaches a real excerpt about where to request a refund to a five-minute promise. Literal verification passes. The passage describes where to ask, while the time limit requires separate evidence. Expose that boundary in the API contract and evaluate semantic support separately through human review or a dedicated RAG evaluation stage.

## End-to-end exercise

Follow the [quick start](../README.en.md) and pass the [context packer](../../0013_orcamento_contexto/README.en.md) report to the verifier. At the default size, the `refund-summary` passage fits and the citation passes. At 16 bytes, only the empty envelope fits, and the same ID produces `unknown_source`.

The lab uses canned answers to exercise the output contract. In a product, validate the model response format first and treat abstention as a normal result the interface can display.

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](../README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Compare an exact quotation, an altered one, and a citation of a missing source. [notebook](../notebooks/citacoes_verificaveis.en.ipynb)

### How to verify the result

Change a word in the quotation or use an ID that was left out of the context. Both must lead to abstention. A literal match confirms the source and passage, while support for the claim requires a separate evaluation.

[Test source](../../tests/test_rag_labs.py)

Run from the repository root.

```bash
python3 -m unittest discover -s tests -p test_rag_labs.py -k test_bad_citations -k test_citations_only
```

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
