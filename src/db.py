import ollama
import psycopg
from pgvector import Vector
from pgvector.psycopg import register_vector

MODEL = "embeddinggemma"

DB_URL = (
    "postgresql://"
    "rag_user:rag_password"
    "@localhost:5432/"
    "rag_course"
)


def get_connection(autocommit: bool = False) -> psycopg.Connection:
    conn = psycopg.connect(DB_URL, autocommit=autocommit)
    register_vector(conn)
    return conn


def create_embedding(text: str) -> Vector:
    response = ollama.embed(
        model=MODEL,
        input=text
    )

    return Vector(response["embeddings"][0])


def create_embeddings(texts: list[str]) -> list[Vector]:
    response = ollama.embed(
        model=MODEL,
        input=texts
    )

    return [
        Vector(embedding)
        for embedding in response["embeddings"]
    ]
