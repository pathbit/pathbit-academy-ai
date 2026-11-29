# Human approval and idempotency in agents

[Português (Brasil)](ARTICLE.md) · [English](ARTICLE.en.md) · [Español](ARTICLE.es.md)

The previous lab selected and called local MCP tools. This example adds a persistent decision to the creation of a support ticket. Every request has an identifier that stays the same across retries. [Local MCP tools](../../0010_mcp_local/article/ARTICLE.en.md)

## Required software

[Python 3.10+](https://www.python.org/downloads/)

[Lab setup and dependencies](../README.en.md)

## Separate proposal, review, and execution

| Step | Actor | Data recorded |
| --- | --- | --- |
| Proposal | Automation or operator | Request identifier, ticket title, and priority |
| Review | Operator | Approval or rejection and operator identifier |
| Execution | Tool client | Ticket identifier tied to the approved proposal |

The executor checks the stored decision. Pending and rejected proposals create no ticket. The same operator can repeat the same decision and receive the stored response. Reusing the proposal key with a different title or priority returns an error, and a completed decision cannot be changed through the demo CLI.

## Keep the database effect idempotent

A client can lose a response after the database commits. When it retries with the original request identifier, the executor reads the approval and inserts the ticket in the same SQLite transaction. A `UNIQUE` constraint keeps one ticket per proposal. `BEGIN IMMEDIATE` starts the write transaction before the check. Two processes sharing the database serialize writes, and the retry returns the ticket already stored once it obtains the transaction. [Source](../src/main.py) · [SQLite transactions](https://www.sqlite.org/lang_transaction.html)

## Verify refusal and retry

Use the quick start to attempt execution while the proposal is pending, record approval, and execute twice. Both successful calls return the same `chamado` identifier. Repeat with a new request key and reject its proposal to check refusal. The optional notebook uses its own temporary database. [Quick start](../README.en.md) · [Notebook](../notebooks/aprovacao_idempotencia.ipynb)

## Bound the guarantee to the system that stores the effect

The local database transaction covers the ticket written in SQLite. For an external ticketing system, send an idempotency key that the destination understands and keep a durable association with its response. In a deployed system the operator identity comes from an authenticated session and decision rights need their own access controls.

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](../README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Try before approval, then compare the identifier returned by two approved attempts. [notebook (in Brazilian Portuguese)](../notebooks/aprovacao_idempotencia.ipynb)

### How to verify the result

A pending proposal must be rejected. After approval, concurrent calls with the same key return the same ticket and SQLite contains one record. This checks the idempotent effect as well as the CLI response.

[Test source](../../tests/test_approval_lab.py)

Run from the repository root.

```bash
python3 -m unittest discover -s tests -p test_approval_lab.py
```

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
