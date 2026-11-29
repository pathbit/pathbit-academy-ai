import argparse
from contextlib import closing
from hashlib import sha256
import json
from pathlib import Path
import sqlite3

DATA = Path(__file__).resolve().parents[1] / "data"


def load_snapshot(path):
    snapshot = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(snapshot, dict) or snapshot.get("complete") is not True:
        raise ValueError("A complete snapshot is required before removing documents.")
    revision = snapshot.get("revision")
    if type(revision) is not int or not 1 <= revision <= 2**63 - 1:
        raise ValueError("Revision must be a positive SQLite integer.")
    documents = snapshot.get("documents")
    if not isinstance(documents, list):
        raise ValueError("Expected a documents list.")
    contents = {}
    for document in documents:
        if not isinstance(document, dict):
            raise ValueError("Each document must be an object.")
        document_id, text = document.get("id"), document.get("text")
        if not isinstance(document_id, str) or not document_id.strip():
            raise ValueError("Document IDs must be nonempty strings.")
        if document_id in contents:
            raise ValueError(f"Duplicate document ID: {document_id}")
        if not isinstance(text, str) or not text.strip():
            raise ValueError(f"Document has no text: {document_id}")
        contents[document_id] = text
    return revision, contents


def sync_snapshot(connection, revision, contents):
    fingerprints = {
        document_id: sha256(text.encode("utf-8")).hexdigest()
        for document_id, text in contents.items()
    }
    connection.execute("PRAGMA foreign_keys = ON")
    with connection:
        connection.execute("BEGIN IMMEDIATE")
        connection.execute("CREATE TABLE IF NOT EXISTS snapshot (revision INTEGER NOT NULL)")
        connection.execute(
            "CREATE TABLE IF NOT EXISTS documents (id TEXT PRIMARY KEY NOT NULL, digest TEXT NOT NULL)"
        )
        connection.execute(
            "CREATE TABLE IF NOT EXISTS chunks ("
            "document_id TEXT NOT NULL REFERENCES documents(id) ON DELETE CASCADE, "
            "position INTEGER NOT NULL, text TEXT NOT NULL, PRIMARY KEY (document_id, position))"
        )

        row = connection.execute("SELECT revision FROM snapshot").fetchone()
        previous = dict(connection.execute("SELECT id, digest FROM documents"))
        if row and revision < row[0]:
            raise ValueError(f"Snapshot revision {revision} is older than applied revision {row[0]}.")
        if row and revision == row[0] and fingerprints != previous:
            raise ValueError(f"Revision {revision} was already used for a different snapshot.")

        inserted = sorted(fingerprints.keys() - previous.keys())
        removed = sorted(previous.keys() - fingerprints.keys())
        shared = fingerprints.keys() & previous.keys()
        updated = sorted(document_id for document_id in shared
                         if fingerprints[document_id] != previous[document_id])
        unchanged = sorted(shared - set(updated))

        for document_id in removed + updated:
            connection.execute("DELETE FROM documents WHERE id = ?", (document_id,))
        chunks_written = 0
        for document_id in inserted + updated:
            connection.execute("INSERT INTO documents VALUES (?, ?)",
                               (document_id, fingerprints[document_id]))
            paragraphs = [paragraph.strip() for paragraph in contents[document_id].split("\n\n")
                          if paragraph.strip()]
            connection.executemany("INSERT INTO chunks VALUES (?, ?, ?)", [
                (document_id, position, paragraph) for position, paragraph in enumerate(paragraphs)
            ])
            chunks_written += len(paragraphs)
        if row is None or revision != row[0]:
            connection.execute("DELETE FROM snapshot")
            connection.execute("INSERT INTO snapshot VALUES (?)", (revision,))
        chunks_total = connection.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]

    return {
        "revision": revision, "inserted": inserted, "updated": updated,
        "removed": removed, "unchanged": unchanged, "chunks_written": chunks_written,
        "chunks_total": chunks_total,
    }


def main():
    parser = argparse.ArgumentParser(description="Synchronize a local SQLite index from a snapshot.")
    parser.add_argument("--db", type=Path, required=True, help="SQLite index containing one corpus")
    parser.add_argument("--snapshot", type=Path, default=DATA / "initial.json")
    args = parser.parse_args()
    try:
        revision, contents = load_snapshot(args.snapshot)
        with closing(sqlite3.connect(args.db)) as connection:
            report = sync_snapshot(connection, revision, contents)
    except (OSError, ValueError, sqlite3.Error) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
