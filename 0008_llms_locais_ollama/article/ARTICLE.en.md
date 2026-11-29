# Local LLM inference with Ollama

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

Run the models as a separate local HTTP service and keep the Python benchmark as its client. After the first download, the lab can infer without a hosted model API. Hardware time, power, and operational costs still matter.

## Required software

[Python 3.13 or 3.14](https://www.python.org/downloads/) · [Ollama](https://ollama.com/download)

[Lab setup and dependencies](../README.en.md)

## Start the server and preserve the weights

The Compose file publishes port 11434 on `127.0.0.1`, sets `OLLAMA_NO_CLOUD=1`, and mounts `ollama-data` to retain downloaded models. It sets a keep-alive, a parallel-request setting, and a container memory limit. Keep-alive can reduce reloads when the model stays resident. On macOS, Docker Desktop runs a Linux VM. A native Ollama installation is a separate option if you want to measure the host GPU. Record the server version, model digests, configuration, and hardware when comparing two runs. Tags and runtime versions can change. [Compose file](../docker-compose.yml) · [Ollama FAQ](https://docs.ollama.com/faq#how-do-i-disable-ollamas-cloud-features)

## Estimate weight and context memory separately

Ollama serves and manages model artifacts. GGUF is a model file format that can hold quantized weights. FP16 uses two bytes per weight, so one billion FP16 parameters use roughly 2 GB before accounting for cache and runtime overhead. Lower-bit representations reduce weight size at a possible quality cost. The working set also includes activations and KV cache. A simplified estimate of the latter is `2 × layers × KV heads × head dimension × context tokens × bytes per element × concurrent sequences`. Grouped-query attention can use fewer KV heads than query heads. Adjust and measure `num_ctx` and concurrency on your hardware.

For dense models at low batch sizes, `memory bandwidth ÷ weight size` gives a rough bandwidth-based estimate of decode throughput. For example, 64 GB/s divided by 1.3 GB is about 49 tokens/s in that simplified model. Real implementations also spend time on cache movement, computation, and scheduling. Check runtime metrics rather than treating the estimate as a hardware limit. [llama.cpp quantization and GGUF](https://github.com/ggml-org/llama.cpp)

## Measure the stages of an HTTP request

The runner posts to `/api/chat` and reads newline-delimited JSON messages. It uses the first nonempty content chunk as the visible time-to-first-token proxy and falls back to total latency when no content arrives. End-to-end time also includes model load and prompt processing. Decode throughput is `eval_count / (eval_duration / 1e9)` because the API reports duration in nanoseconds. `num_predict` limits generation length. Compare warm and cold measurements and watch for memory pressure, swapping, and thermal throttling. [Benchmark source](../src/ollama_lab.py) · [Ollama chat API](https://docs.ollama.com/api/chat)

## Interpret the saved benchmark

| Model | Mean TTFT (ms) | Mean total (ms) | Tokens/s | Mean generated tokens |
| --- | ---: | ---: | ---: | ---: |
| `qwen2.5:0.5b` | 62.4 | 592.7 | 187.8 | 73.7 |
| `qwen2.5:1.5b` | 81.3 | 320.0 | 106.1 | 21.2 |
| `llama3.2:1b` | 47.5 | 436.1 | 89.0 | 33.3 |

There were 12 chat measurements per model. The smaller Qwen had the highest generation throughput, the larger Qwen had the lowest total latency, and the Llama had the shortest TTFT. Response lengths differ across the models. In the five-case planner check, each Qwen model selected the expected tool five times and Llama failed the lab’s payload validator on all five. The historical `json_valido` name encompasses more than JSON syntax in that test. [Chat results](../data/benchmark_resumo.csv) · [Planner results](../data/structured_output.csv)

## Run and check local retrieval

`/api/embed` lets the same server produce vectors. The lab uses `nomic-embed-text`, measures document and query batches, and compares vectors by cosine similarity. The reference run retrieved the expected item first on every tested query for eight indexed documents, with 768-dimensional vectors. Its document batch took 1,278.4 ms and its query batch took 43.7 ms. Validate retrieval in your intended language and corpus, and record actual context limits from your artifact. The file size on disk is separate from peak resident memory. [Embedding results](../data/embedding_summary.csv) · [Ollama embed API](https://docs.ollama.com/api/embed)

Run the short benchmark or open the notebook to inspect the reference results. The next labs add a schema to inference and then manage tool calls via MCP. [Quick start](../README.en.md) · [Structured output](../../0009_saida_estruturada/article/ARTICLE.en.md) · [Local MCP](../../0010_mcp_local/article/ARTICLE.en.md)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](../README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Compare time to first token and total duration on the same machine. [notebook (in Brazilian Portuguese)](../notebooks/llms_locais_ollama.ipynb)

### How to verify the result

The simulated stream starts with an empty event, delivers “OK” in two pieces and reports two tokens in 200 ms of generation. The client must measure 100 ms to first content, 400 ms total and 10 generation tokens per second. Each metric has a different basis.

[Test source](../../tests/test_review_regressions.py) · [Test dependencies](../../tests/requirements.txt)

Run from the repository root.

```bash
python3 -m unittest discover -s tests -p test_review_regressions.py -k test_ollama_stream
```

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
