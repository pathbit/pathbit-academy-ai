# Structured output with local LLMs

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

A response that parses as JSON can still omit a required field or select the wrong support tool. The lab measures three properties separately: parseability, schema compliance, and agreement with the expected answer.

## Required software

[Python 3.13 or 3.14](https://www.python.org/downloads/) · [Ollama](https://ollama.com/download)

[Lab setup and dependencies](../README.en.md)

## Compare three output modes

Free-text mode asks for a format in the prompt. JSON mode asks the runtime to constrain syntax with `format: "json"`. Schema mode sends an object schema in `format`, including required keys, types, enum values, and restrictions on extra properties where supported. For example, a schema can require that `tool` belong to the known set and that `confianca` be numeric. Parse the final response and validate it again in the consumer, including when an incomplete generation hits a time or token limit. [Structured output documentation](https://docs.ollama.com/capabilities/structured-outputs) · [JSON Schema 2020-12](https://json-schema.org/draft/2020-12)

## Understand grammar-guided sampling

On each decoding step, the runtime evaluates logits for the vocabulary. A supported grammar determines the tokens compatible with the current prefix. Masking the other logits sets their selection probability to zero. Nested JSON can need stack-managed parser state, and support for JSON Schema keywords varies by runtime. This limits possible output formats. Any permitted tool can still be the wrong choice for the request.

## Inspect the reference benchmark

The tests cover tool selection, product extraction, and incident classification across three compact models. The saved report has 18 rows per mode. The runner can retry on parsing or schema errors, so 54 recorded rows can represent more than 54 HTTP requests. The parsing path can strip code fences.

| Mode | Parse (%) | Schema (%) | Semantic accuracy (%) | Mean latency (ms) |
| --- | ---: | ---: | ---: | ---: |
| Free text | 0.0 | 0.0 | 0.0 | 3,007.7 |
| JSON | 88.9 | 0.0 | 0.0 | 1,158.3 |
| Schema | 100.0 | 100.0 | 44.4 | 400.5 |

The schema condition returned 100% parse and schema compliance on this fixture, with only 44.4% semantic accuracy. The runner retries once with a changed temperature after a format failure. Rerunning inference can recover a transient format problem and adds cost. Design a bounded failure path before connecting an output to any write operation. [Results by mode](../data/structured_resumo.csv) · [Benchmark script](../src/structured_lab.py)

## Validate at the software boundary

With Pydantic v2, declare `Literal` options, bounds, and field validators on a `BaseModel`. Use `model_json_schema()` to obtain the format you send to the provider and `model_validate_json()` on the response you receive. Handle `ValidationError` and transport failures before using the result. Application rules still determine whether it is safe to accept a proposed action. JSON object key order is not part of this contract. If a specific runtime shows an order-dependent output change, measure it as a separate experiment. Test large enums and grammar-processing cost with representative configurations. [Pydantic models](https://docs.pydantic.dev/latest/concepts/models/)

## Measure a separate routing baseline

For a fixed set of three route labels, the lab also embeds the request and the label descriptions with `nomic-embed-text`, then selects the highest similarity. The saved run records six correct routes, a mean of 12.97 ms, an upper-middle value reported as p50 of 13.61 ms, and p95 of 17.22 ms. The historical System 1 filename contains this embedding result. It provides no benchmark of commercial decision models. Similarity by itself provides no calibrated confidence, and the routing task is narrower than extraction plus text generation. Test abstention and thresholds on held-out cases. [Embedding baseline artifact](../data/system_one_comparativo.json) For typed decision-model examples, see [lab 0021](../../0021_decisoes_tipadas/README.en.md).

Use the quick start to reproduce the three output modes or open the notebook. The next article connects evaluated plans to explicitly validated tools. [Quick start](../README.en.md) · [Local MCP](../../0010_mcp_local/article/ARTICLE.en.md)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](../README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Compare JSON conformity and decision accuracy for the same inputs. [notebook (in Brazilian Portuguese)](../notebooks/saida_estruturada.ipynb)

### How to verify the result

The simulated reply returns 30 days for a statement that said 10. It passes JSON Schema and fails the semantic check. The test confirms that the lab retries invalid formatting and leaves business correctness to the evaluation.

[Test source](../../tests/test_review_regressions.py) · [Test dependencies](../../tests/requirements.txt)

Run from the repository root.

```bash
python3 -m unittest discover -s tests -p test_review_regressions.py -k test_structured_output -k test_retry_accumulates
```

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
