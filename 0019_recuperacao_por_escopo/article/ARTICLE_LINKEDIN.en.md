# Scope-aware evidence retrieval

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0019_recuperacao_por_escopo/article/ARTICLE_LINKEDIN.md) · [English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0019_recuperacao_por_escopo/article/ARTICLE_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0019_recuperacao_por_escopo/article/ARTICLE_LINKEDIN.es.md)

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

[Lab guide](https://github.com/pathbit/pathbit-academy-ai/blob/master/0019_recuperacao_por_escopo/README.en.md)

`north-support` receives `north-policy` and `north-guide` despite the excluded passages’ higher scores. `south-support` receives `south-policy`. `north-guest` receives `no_evidence`.

### Option 2. Check the isolated case

Run this test from the repository root.

```bash
python3 -m unittest discover -s tests -p test_evidence_delivery.py -k scope
```

[Automated tests](https://github.com/pathbit/pathbit-academy-ai/blob/master/tests/test_evidence_delivery.py)

### How to verify the result

Try `--top 1`. The best authorized passage must still appear. A filter applied after the cutoff could drop it. Check that the guest output also has an empty list.

[Full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0019_recuperacao_por_escopo/article/ARTICLE.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
