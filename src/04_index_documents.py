from db import create_embeddings, get_connection
from documents import DOCUMENTS


def index_documents(documents: list[dict]) -> None:
    texts = [document["content"] for document in documents]
    embeddings = create_embeddings(texts)

    if len(embeddings) != len(documents):
        raise ValueError(
            "Number of embeddings does not match number of documents"
        )

    with get_connection(autocommit=True) as conn:
        for document, embedding in zip(documents, embeddings):
            conn.execute(
                """
                INSERT INTO documents (title, content, category, embedding)
                VALUES (%s, %s, %s, %s)
                """,
                (
                    document["title"],
                    document["content"],
                    document.get("category"),
                    embedding,
                )
            )

    print(f"Indexed {len(documents)} documents.")


if __name__ == "__main__":
    index_documents(DOCUMENTS)
