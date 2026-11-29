# Keeping RAG documents current

[Português (Brasil)](https://github.com/pathbit/pathbit-academy-ai/blob/master/0015_ingestao_incremental/article/ARTICLE_LINKEDIN.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0015_ingestao_incremental/article/ARTICLE_LINKEDIN.es.md)

Your assistant finds an old deadline because the source changed and the index retained both versions. Each document in this lab has a stable ID, and a content hash detects what needs rebuilding. Chunk updates and deletions run within one SQLite transaction.

Load the first revision, apply the second, and repeat the second. The report shows four, three, and zero chunk writes. The retired form and outdated deadline leave the index.

[Full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0015_ingestao_incremental/article/ARTICLE.en.md) · Find the code, data, and commands in the [lab](https://github.com/pathbit/pathbit-academy-ai/blob/master/0015_ingestao_incremental/README.en.md).

## Required software

[Python 3.10+](https://www.python.org/downloads/)

[Lab setup and dependencies](https://github.com/pathbit/pathbit-academy-ai/blob/master/0015_ingestao_incremental/README.en.md)

## Show-Me-The-Code

### Option 1. Follow the lab guide

[Lab guide](https://github.com/pathbit/pathbit-academy-ai/blob/master/0015_ingestao_incremental/README.en.md)

### Option 2. Reproduce the case in a lab copy

Open the notebook in a separate copy of the repository to preserve your working results.

Use a disposable index and repeat the revision to confirm that zero chunks are written. [notebook](https://github.com/pathbit/pathbit-academy-ai/blob/master/0015_ingestao_incremental/notebooks/ingestao_incremental.en.ipynb)

### How to verify the result

The two snapshots write 4 and 3 chunks. Applying the second revision again writes zero. A simulated write failure must leave the previous revision intact. Check both the counts and the stored state.

Find the procedure and expected outcome in the [full article](https://github.com/pathbit/pathbit-academy-ai/blob/master/0015_ingestao_incremental/article/ARTICLE.en.md#how-to-verify-the-result).

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
