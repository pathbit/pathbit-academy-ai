# Scope-aware evidence retrieval

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

Two teams use the same catalog. The best-scoring match belongs to the wrong team. Once the generator has received that passage, hiding its title in the interface comes too late.

## Required software

Install [Python 3.10 or later](https://www.python.org/downloads/). The CLI uses the standard library and works offline. On Windows, use `py -3` instead of `python3`.

## Filter before ranking and limiting results

Each passage in this lab has a tenant and a group. A synthetic identity context lists authorized groups. Retrieval applies both attributes, drops passages with missing access metadata, then ranks the scores. An out-of-scope passage stays out of context even if it has the highest score.

## Inspect what crosses the boundary

The report includes only authorized passages. In a product, obtain identity from a verified session, apply the filter in the index query, and make the cache and telemetry respect the same scope. The `--principal` option selects a synthetic identity in a local program.

## The score ranks sources that are already allowed

For `north-support`, the items scoring 0.99 and 0.98 are excluded for different reasons. The first belongs to tenant `south` and the second to the tenant's own finance group. The item without a group is also excluded. Only then do 0.73 and 0.63 determine the order. If the system takes the first two results before filtering, both allowed items are excluded by construction.

## Show-Me-The-Code

### Option 1. Run from the lab guide

[Lab guide](../README.en.md)

`north-support` receives `north-policy` and `north-guide` despite the excluded passages’ higher scores. `south-support` receives `south-policy`. `north-guest` receives `no_evidence`.

### Option 2. Check the isolated case

Run from the repository root.

```bash
python3 -m unittest discover -s tests -p test_evidence_delivery.py -k scope
```

[Lab source](../src/main.py) · [Automated tests](../../tests/test_evidence_delivery.py) · [Optional notebook](../notebooks/recuperacao_por_escopo.en.ipynb)

### How to verify the result

Try `--top 1`. The best authorized passage must still appear. A filter applied after the cutoff could drop it. Check that the guest output also has an empty list.

## References and next steps

[Previous chapter](../../0018_vigencia_de_evidencias/article/ARTICLE.en.md) · [Azure AI Search security filters](https://learn.microsoft.com/en-us/azure/search/search-security-trimming-for-azure-search) · [Continue in the series catalog](../../README.en.md)

Next article · [Release gates for RAG answers](../../0020_gate_de_respostas_rag/article/ARTICLE.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
