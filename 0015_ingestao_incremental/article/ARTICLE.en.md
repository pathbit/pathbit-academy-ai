# Incremental RAG ingestion with snapshots and SQLite

[Português (Brasil)](ARTICLE.md) · [Español](ARTICLE.es.md)

A support assistant needs to find the current refund deadline. If the source changes it from 14 to 30 days and the index retains both versions, retrieval can return outdated text. The first step of this lab builds a local index. The second updates only the affected documents and removes the retired form.

## Required software

[Python 3.10+](https://www.python.org/downloads/)

[Lab setup and dependencies](../README.en.md)

## Give each document a stable identity

A [snapshot](../data/initial.json) contains the complete set of documents for one corpus and has an increasing revision. Each entry carries a stable `id` and its text. The ID of `refund` stays the same when the deadline changes. The SHA-256 fingerprint of the UTF-8 text changes and signals that its chunks need rebuilding. The comparison is sensitive to spaces and line breaks. If you normalize text, apply the same normalization to every ingestion. [hashlib documentation](https://docs.python.org/3/library/hashlib.html)

The lab uses one database per corpus. An ID missing from a complete snapshot qualifies for removal. Set `complete: true` only after you confirm that you collected every page from the source. A partial feed needs a separate contract with explicit changes and deletions. Use increasing revisions from the source so the index can reject late deliveries.

## Apply the revision in one transaction

The script starts a write transaction with `BEGIN IMMEDIATE` before reading the stored hashes. This keeps insert, replacement, and deletion decisions inside the transaction that publishes the new revision. A foreign key with `ON DELETE CASCADE` removes all chunks of a deleted or updated document. The script then splits new and modified text into paragraphs and stores the chunks. A write failure rolls back the changes, including the revision update. [SQLite transactions](https://www.sqlite.org/lang_transaction.html) · [SQLite foreign keys](https://www.sqlite.org/foreignkeys.html)

The [script](../src/main.py) rejects an older revision and a reused revision with different content. Reapplying the same revision with the same hashes reports zero chunk writes. It still computes hashes when comparing full snapshots.

## Verify which documents changed

Run the [quick start](../README.en.md). The first snapshot writes four chunks. The second writes three across the new `receipts` document and the updated `refund` document. It deletes `legacy-form` and preserves `opening-hours`. The third run repeats the second snapshot and reports `chunks_written: 0`. Revision 2 has four chunks in total, including the preserved one.

In a real index, track the chunker and embedding model versions alongside the text version. A change to either one means recomputing affected chunks or vectors even when the document text is identical. This lab stores text in SQLite. With an external vector index, define how to publish a consistent revision across both stores and retry an interrupted publication.

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](../README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Use a disposable index and repeat the revision to confirm that zero chunks are written. [notebook](../notebooks/ingestao_incremental.en.ipynb)

### How to verify the result

The two snapshots write 4 and 3 chunks. Applying the second revision again writes zero. A simulated write failure must leave the previous revision intact. Check both the counts and the stored state.

[Test source](../../tests/test_rag_labs.py)

Run from the repository root.

```bash
python3 -m unittest discover -s tests -p test_rag_labs.py -k test_incremental_ingestion
```

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
