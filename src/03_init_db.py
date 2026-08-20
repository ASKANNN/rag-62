from db import get_connection

with get_connection(autocommit=True) as conn:
    conn.execute("CREATE EXTENSION IF NOT EXISTS vector")

    conn.execute("DROP TABLE IF EXISTS documents")

    conn.execute(
        """
        CREATE TABLE documents (
            id BIGSERIAL PRIMARY KEY,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            category TEXT,
            embedding VECTOR(768) NOT NULL,
            created_at TIMESTAMPTZ NOT NULL DEFAULT now()
        )
        """
    )

    conn.execute(
        """
        CREATE INDEX documents_embedding_idx
            ON documents
            USING hnsw (embedding vector_cosine_ops)
        """
    )

print("Database initialized.")
