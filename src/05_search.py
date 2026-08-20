from db import create_embedding, get_connection


def semantic_search(query: str, limit: int = 3):
    query_embedding = create_embedding(query)

    with get_connection() as conn:
        result = conn.execute(
            """
            SELECT title,
                   content,
                   embedding <=> %s AS cosine_distance
            FROM documents
            ORDER BY embedding <=> %s
            LIMIT %s
            """,
            (
                query_embedding,
                query_embedding,
                limit,
            )
        )

        return result.fetchall()


def print_results(query: str, results) -> None:
    print(f"\nQuery: {query}\n")

    for index, (title, content, distance) in enumerate(results, start=1):
        similarity = 1 - distance
        print(f"{index}. {title}")
        print(f"   similarity: {similarity:.4f}")
        print(f"   {content}")
        print()


if __name__ == "__main__":
    query = (
        "How can a Python program do other work "
        "while waiting for network operations?"
    )

    print_results(query, semantic_search(query))


    # "How do I split a big app into smaller independent services?" →  Microservices
    # "How can I make sure a webpage still works when it's translated for screen readers?" → HTML Semantics
    # "How do multiple servers share incoming traffic evenly?" → Load Balancing
    # "What lets a client ask for only the exact fields it needs from an API?" → GraphQL
    # "How do I safely run automated tests before deploying new code?" → CI/CD Pipelines или Unit Testing with pytest
    # "How does a computer program learn patterns from data?" → Neural Networks
