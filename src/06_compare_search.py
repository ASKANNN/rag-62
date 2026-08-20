import re
from importlib import import_module

from db import get_connection

semantic_search = import_module("05_search").semantic_search

QUERIES = [
    "PostgreSQL database indexes for faster queries",
    "keeping a user logged in without storing session state on the server",
    "avoiding repeated trips to a slow disk by keeping hot data in RAM",
]


def keyword_search(query: str, limit: int = 3):
    words = re.findall(r"\w+", query.lower())
    tsquery = " | ".join(words)

    with get_connection() as conn:
        result = conn.execute(
            """
            SELECT title,
                   content,
                   ts_rank(
                       to_tsvector('english', title || ' ' || content),
                       to_tsquery('english', %s)
                   ) AS rank
            FROM documents
            WHERE to_tsvector('english', title || ' ' || content)
                  @@ to_tsquery('english', %s)
            ORDER BY rank DESC
            LIMIT %s
            """,
            (tsquery, tsquery, limit)
        )

        return result.fetchall()


def print_results(label: str, rows, score_name: str) -> None:
    print(f"  [{label}]")

    if not rows:
        print("    (no matches found)")
        return

    for index, (title, _content, score) in enumerate(rows, start=1):
        print(f"    {index}. {title}  ({score_name}: {score:.4f})")


if __name__ == "__main__":
    for query in QUERIES:
        print(f"\nQuery: {query}")

        keyword_rows = keyword_search(query)
        semantic_rows = [
            (title, content, 1 - distance)
            for title, content, distance in semantic_search(query)
        ]

        print_results("keyword", keyword_rows, "rank")
        print_results("semantic", semantic_rows, "similarity")

    print(
        "\nTakeaway: for the query "
        f"\"{QUERIES[2]}\" keyword search fails to find the "
        "'Redis Caching' document (its text has none of the words "
        "disk/hot/RAM/repeated) and instead surfaces irrelevant "
        "documents through random word overlap. Semantic search finds "
        "'Redis Caching' as the top result, because the query and the "
        "document are close in meaning, not in wording."
    )
