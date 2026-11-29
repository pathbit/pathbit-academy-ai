# Agents and tool calling with local models

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

In a support workflow, an agent must turn a request into an action that the application can inspect before execution. This lab separates filtering, planning, tool execution, retrieval, and response generation. It uses Qwen2.5-0.5B-Instruct for the planner and reply, with multilingual MiniLM embeddings for routing and search.

## Required software

[Python 3.13 or 3.14](https://www.python.org/downloads/)

[Lab setup and dependencies](../README.en.md)

## Run simple rules before the planner

The lab begins with a keyword filter and stops blocked scenarios before planning or tool execution. That teaching example has false positives and misses inputs. For real effects, check authorization and arguments independently of the model. Explicit business rules handle predictable intents. Invoice and cancellation questions route to the policy lookup, and known technical incidents route to the mock ticket tool. Those cases skip the generative planner. The lab still calculates an embedding route for comparison and generates an answer after the selected tool responds. [Agent runner](../src/agent_runner.py)

![Triage before the model](../assets/02.png)

## Compare the JSON plan and the embedding router

On other requests, a prompt asks for `tool`, `argument`, and `reason`. The parser extracts an object and checks that all three values are strings. The embedding router independently ranks tool descriptions by cosine similarity to the request. If parsing fails, the lab uses the highest-ranked tool. If the planner disagrees with the router and the router score is at least 0.50, it uses the router’s choice. This threshold is a heuristic for the exercise. Similarity scores do not establish authority or calibrated confidence.

## Execute a local tool and synthesize the response

`buscar_politica` retrieves the closest policy from the local knowledge base. `criar_ticket` produces a simulated ticket identifier and priority. Other paths use the direct-response policy. The tool result becomes input to the final answer generator, so inspect the recorded result separately from the prose the user sees. The lab can execute with downloaded weights and packages on local hardware. [Tool catalog](../data/tool_registry.json) · [Knowledge base](../data/knowledge_base.json)

## Inspect decisions and operational limits

The CSV and JSONL outputs record the source of the decision, the planner and router choices where applicable, the selected tool, and the resulting response. The fixtures are synthetic. A deployed system needs access controls, data minimization, and retention settings for its logs. Test the full scenario set and compare memory and timing on deployment hardware. The lab records no peak-memory guarantee. [Quick start](../README.en.md) · [Local inference with Ollama](../../0008_llms_locais_ollama/article/ARTICLE.en.md) · [ReAct research paper](https://arxiv.org/abs/2210.03629)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](../README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Compare an accepted call with a case blocked before execution. [notebook (in Brazilian Portuguese)](../notebooks/agentes_tool_calling.ipynb)

### How to verify the result

Compare a request for a duplicate invoice with a checkout error. The rules select policy lookup and ticket creation respectively. The test also rejects an argument of the wrong type before the plan can call a tool.

[Test source](../../tests/test_review_regressions.py) · [Test dependencies](../../tests/requirements.txt)

Run from the repository root.

```bash
python3 -m unittest discover -s tests -p test_review_regressions.py -k test_agent_ -k test_planner_rejects
```

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
