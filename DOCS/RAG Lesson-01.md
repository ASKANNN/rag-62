# RAG Fundamentals — Lesson 1

## Embeddings and Vector Search with PostgreSQL + pgvector

---

## 1. Learning Objectives

By the end of this lesson, you should be able to:

* explain the difference between keyword search and semantic search;
* explain what an **embedding** is;
* understand what **embedding dimensions** mean;
* generate text embeddings using Ollama;
* calculate similarity between embeddings;
* explain what a **vector database** is;
* explain the role of **pgvector** in PostgreSQL;
* store embeddings in PostgreSQL;
* perform semantic similarity search with pgvector;
* explain the difference between exact and approximate nearest-neighbor search;
* build a small semantic search application in Python.

This lesson focuses on the **retrieval foundation** required for RAG.

We will not use LangChain or an LLM for generating answers yet.

The main pipeline in this lesson is:

```text
Text
  ↓
Embedding Model
  ↓
Vector
  ↓
PostgreSQL + pgvector
  ↓
Similarity Search
  ↓
Relevant Documents
```

In the next lesson, this retrieval pipeline will become part of a complete RAG system.

---

# 2. Why Do We Need Semantic Search?

Consider the following document:

```text
Python's asyncio library coordinates coroutines using an event loop
and allows tasks to yield control while they are waiting for I/O.
```

Now imagine that a user searches for:

```text
How can a Python program avoid blocking while several requests are waiting?
```

A traditional keyword search may have problems.

The query does not contain:

```text
asyncio
coroutine
event loop
yield control
```

However, a human can easily understand that the query and the document discuss very similar concepts.

This is the difference between:

```text
keyword similarity
```

and:

```text
semantic similarity
```

Semantic search attempts to find information according to **meaning**, not only according to matching words.

---

# 3. Keyword Search vs Semantic Search

A traditional SQL search could look like this:

```sql
SELECT *
FROM documents
WHERE content ILIKE '%event loop%';
```

This works if the user knows the words that appear in the document.

But consider:

```text
Document:
Python's asyncio library coordinates coroutines using an event loop.

Query:
How can Python execute other work while waiting for I/O?
```

The meaning is related, but the words are different.

Semantic search solves this problem using **embeddings**.

---

# 4. What Is an Embedding?

An embedding is a numerical representation of some data.

For text, an embedding model converts text into a vector:

```text
"Python supports asynchronous programming"

                ↓

         Embedding Model

                ↓

[0.031, -0.082, 0.114, ..., -0.017]
```

Instead of comparing strings directly, we can compare their vectors.

Conceptually:

```text
Text A ──→ Vector A
Text B ──→ Vector B

             ↓

       Compare vectors
```

If two texts have similar meaning, their vectors will usually be relatively close in the embedding space.

For example:

```text
"The dog is sleeping."

"A puppy is taking a nap."
```

should normally be much closer semantically than:

```text
"PostgreSQL supports transactions."
```

---

# 5. Embedding Dimensions

A vector contains multiple numbers.

For example:

```text
[0.2, 0.5]
```

is a **2-dimensional vector**.

```text
[0.2, 0.5, -0.7]
```

is a **3-dimensional vector**.

Real embedding models normally use hundreds or thousands of dimensions.

In this lesson we will use:

```text
embeddinggemma
```

with Ollama.

The default EmbeddingGemma model produces embeddings with **768 dimensions**. Ollama's embedding API returns vectors that are L2-normalized to unit length.

Conceptually:

```text
text
 ↓
embeddinggemma
 ↓
[ x1, x2, x3, ..., x768 ]
```

Each coordinate individually usually has no useful human-readable meaning.

The useful information comes from the **position of the complete vector relative to other vectors**.

---

# 6. Embedding Models and LLMs Are Not the Same Thing

An embedding model and a generative LLM perform different jobs.

An LLM usually performs tasks such as:

```text
prompt
  ↓
LLM
  ↓
generated text
```

An embedding model performs:

```text
text
  ↓
Embedding Model
  ↓
vector
```

For example:

```text
"How does asyncio work?"
```

may become something conceptually similar to:

```text
[0.041, -0.118, 0.027, ..., 0.064]
```

The embedding model does **not** answer the question.

It creates a numerical representation that can later be used for search.

This distinction is fundamental for understanding RAG.

---

# 7. Ollama Embeddings

Ollama supports dedicated embedding models and provides an embedding API designed for semantic search, retrieval, and RAG. Current recommended models include `embeddinggemma`, `qwen3-embedding`, and `all-minilm`.

For this course we will use:

```text
embeddinggemma
```

It is relatively small, designed specifically for embedding tasks, and supports multilingual text.

---

# 8. Project Setup

Create a project directory:

```text
rag-lesson-01/
│
├── docker-compose.yml
├── requirements.txt
│
└── src/
    ├── 01_embeddings.py
    ├── 02_similarity.py
    ├── 03_init_db.py
    ├── 04_index_documents.py
    └── 05_search.py
```

Create a Python virtual environment:

```bash
python -m venv .venv
```

Activate it.

Linux/macOS:

```bash
source .venv/bin/activate
```

Install the required libraries:

```bash
python -m pip install ollama "psycopg[binary]" pgvector numpy
```

Alternatively, create `requirements.txt`:

```text
ollama
psycopg[binary]
pgvector
numpy
```

and run:

```bash
python -m pip install -r requirements.txt
```

LangChain is intentionally **not installed yet**.

---

# 9. Install the Embedding Model

Make sure Ollama is running.

Download the embedding model:

```bash
ollama pull embeddinggemma
```

Check installed models:

```bash
ollama list
```

---

# 10. Generate Your First Embedding

Create:

```text
src/01_embeddings.py
```

```python
import ollama


MODEL = "embeddinggemma"

text = "Python supports asynchronous programming with asyncio."

response = ollama.embed(
    model=MODEL,
    input=text
)

embedding = response["embeddings"][0]

print(type(embedding))
print("Dimensions:", len(embedding))
print("First 10 values:")
print(embedding[:10])
```

Run:

```bash
python src/01_embeddings.py
```

You should see something similar to:

```text
<class 'list'>

Dimensions: 768

First 10 values:
[0.01, -0.03, 0.02, ...]
```

The exact numbers are not important.

The important result is:

```text
text
  ↓
embeddinggemma
  ↓
768-dimensional vector
```

---

# 11. Generate Embeddings for Multiple Texts

Ollama can generate embeddings for multiple strings in one request.

Example:

```python
import ollama


MODEL = "embeddinggemma"

texts = [
    "Python supports asynchronous programming.",
    "PostgreSQL is a relational database.",
    "React is used for building user interfaces."
]

response = ollama.embed(
    model=MODEL,
    input=texts
)

embeddings = response["embeddings"]

print("Number of vectors:", len(embeddings))

for embedding in embeddings:
    print(len(embedding))
```

Expected structure:

```text
3 texts

        ↓

embedding model

        ↓

3 vectors

vector 1 → 768 dimensions
vector 2 → 768 dimensions
vector 3 → 768 dimensions
```

Batch embedding is useful because real systems often need to process many documents.

---

# 12. How Do We Compare Vectors?

Suppose we have two vectors:

```text
A = [a1, a2, ..., an]
B = [b1, b2, ..., bn]
```

We need a way to measure whether they are close.

Common metrics include:

* Euclidean / L2 distance;
* inner product;
* cosine similarity;
* cosine distance.

For semantic text search, cosine similarity is frequently used.

Ollama specifically recommends cosine similarity for most semantic-search use cases.

---

# 13. Cosine Similarity

Cosine similarity compares the **direction** of two vectors.

The formula is:

```text
                  A · B
cos(A, B) = -------------------
              ||A|| × ||B||
```

where:

```text
A · B
```

is the dot product and:

```text
||A||
```

is the vector magnitude.

The result is generally between:

```text
-1 and 1
```

For many text embedding models, useful semantic comparisons are usually concentrated in a smaller range.

Higher cosine similarity means that vectors point in more similar directions.

Conceptually:

```text
similar direction

A ─────────►
B ────────►

high cosine similarity
```

Compared with:

```text
A ─────────►

             ▲
             │
             │ B

lower cosine similarity
```

---

# 14. Calculate Cosine Similarity in Python

Create:

```text
src/02_similarity.py
```

```python
import numpy as np
import ollama


MODEL = "embeddinggemma"


def get_embedding(text: str) -> np.ndarray:
    response = ollama.embed(
        model=MODEL,
        input=text
    )

    return np.array(
        response["embeddings"][0],
        dtype=np.float32
    )


def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    return np.dot(a, b) / (
        np.linalg.norm(a) * np.linalg.norm(b)
    )


text_a = "A dog is running through the park."
text_b = "A puppy is running outside."
text_c = "PostgreSQL supports database transactions."

embedding_a = get_embedding(text_a)
embedding_b = get_embedding(text_b)
embedding_c = get_embedding(text_c)

print(
    "A vs B:",
    cosine_similarity(embedding_a, embedding_b)
)

print(
    "A vs C:",
    cosine_similarity(embedding_a, embedding_c)
)
```

We expect:

```text
similarity(A, B)
```

to normally be greater than:

```text
similarity(A, C)
```

The exact values may vary between model versions.

---

# 15. Important Rule: Use the Same Embedding Model

Suppose documents were indexed using:

```text
embeddinggemma
```

but the user query was embedded using another model.

Then we would effectively be comparing coordinates from different vector spaces.

That comparison is generally meaningless.

Therefore:

> Use the same embedding model for indexing documents and embedding search queries.

This is also explicitly recommended by Ollama.

---

# 16. What Is a Vector Database?

Imagine that we have:

```text
10 documents
```

Comparing a query vector against all 10 documents is easy.

Now imagine:

```text
10,000 documents

1,000,000 documents

100,000,000 documents
```

We need a system that can:

1. store vectors;
2. associate vectors with original data;
3. calculate distances between vectors;
4. find the nearest vectors efficiently.

This is the role normally associated with a **vector database** or **vector store**.

A simplified structure might look like:

| id | content                    | embedding            |
| -: | -------------------------- | -------------------- |
|  1 | Python asyncio...          | `[0.12, -0.03, ...]` |
|  2 | PostgreSQL transactions... | `[0.01, 0.07, ...]`  |
|  3 | React components...        | `[-0.02, 0.11, ...]` |

The search becomes:

```text
query
  ↓
query embedding
  ↓
compare with stored embeddings
  ↓
find nearest vectors
  ↓
return corresponding documents
```

---

# 17. What Is pgvector?

We already know PostgreSQL.

Instead of introducing a completely different database system, we can add vector capabilities to PostgreSQL.

**pgvector is an extension for PostgreSQL that adds vector storage and vector similarity search.**

It supports exact and approximate nearest-neighbor search and several distance metrics, including L2 distance, inner product, cosine distance, and L1 distance.

Conceptually:

```text
PostgreSQL
│
├── INTEGER
├── TEXT
├── BOOLEAN
├── JSONB
└── VECTOR        ← pgvector
```

This gives us an important advantage:

```text
relational data
+
metadata
+
vectors
```

can live in the same database.

For example:

```text
documents

id
title
category
author
created_at
content
embedding
```

Vector search therefore does not replace SQL.

It extends what PostgreSQL can do.

---

# 18. Run PostgreSQL + pgvector in Docker

Create:

```text
docker-compose.yml
```

```yaml
services:

  postgres:
    image: pgvector/pgvector:0.8.6-pg17

    container_name: rag-postgres

    environment:
      POSTGRES_DB: rag_course
      POSTGRES_USER: rag_user
      POSTGRES_PASSWORD: rag_password

    ports:
      - "5432:5432"

    volumes:
      - pgvector_data:/var/lib/postgresql/data

    healthcheck:
      test:
        [
          "CMD-SHELL",
          "pg_isready -U rag_user -d rag_course"
        ]
      interval: 5s
      timeout: 5s
      retries: 5


volumes:
  pgvector_data:
```

The official pgvector project provides Docker images that extend PostgreSQL with pgvector support.

Start the database:

```bash
docker compose up -d
```

Check the container:

```bash
docker compose ps
```

You can also inspect logs:

```bash
docker compose logs postgres
```

---

# 19. Connect to PostgreSQL

Open `psql` inside the container:

```bash
docker compose exec postgres \
  psql -U rag_user -d rag_course
```

Now PostgreSQL commands can be executed directly.

---

# 20. Enable pgvector

pgvector must be enabled for a database:

```sql
CREATE EXTENSION IF NOT EXISTS vector;
```

Verify:

```sql
SELECT extname, extversion
FROM pg_extension
WHERE extname = 'vector';
```

Creating the extension adds vector-related types and operators to PostgreSQL.

---

# 21. First Vector Table

Before using real 768-dimensional embeddings, let us work with vectors that humans can read.

Create:

```sql
CREATE TABLE vector_demo (
    id BIGSERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    embedding VECTOR(3) NOT NULL
);
```

Here:

```text
VECTOR(3)
```

means:

```text
3-dimensional vector
```

Insert some vectors:

```sql
INSERT INTO vector_demo (name, embedding)
VALUES
    ('A', '[1, 0, 0]'),
    ('B', '[0.8, 0.2, 0]'),
    ('C', '[0, 1, 0]'),
    ('D', '[0, 0, 1]');
```

Check:

```sql
SELECT *
FROM vector_demo;
```

---

# 22. Distance Operators in pgvector

pgvector provides SQL operators for vector distances.

Some important operators are:

| Operator | Meaning                 |
| -------- | ----------------------- |
| `<->`    | L2 / Euclidean distance |
| `<#>`    | negative inner product  |
| `<=>`    | cosine distance         |
| `<+>`    | L1 distance             |

For semantic text search we will use:

```text
<=>
```

which calculates **cosine distance**.

Important:

```text
cosine distance
```

and:

```text
cosine similarity
```

are related, but they are not identical.

pgvector uses:

```text
cosine_distance = 1 - cosine_similarity
```

Therefore:

```text
smaller distance
=
more similar
```

---

# 23. Search for the Nearest Vector

Suppose our query vector is:

```text
[1, 0, 0]
```

Run:

```sql
SELECT
    name,
    embedding,
    embedding <=> '[1, 0, 0]' AS cosine_distance
FROM vector_demo
ORDER BY cosine_distance;
```

Vector `A` should be the nearest because:

```text
A = [1, 0, 0]

query = [1, 0, 0]
```

They have exactly the same direction.

---

# 24. Convert Distance to Similarity

pgvector documentation shows cosine similarity as:

```sql
1 - cosine_distance
```

Therefore:

```sql
SELECT
    name,
    1 - (embedding <=> '[1, 0, 0]') AS cosine_similarity
FROM vector_demo
ORDER BY cosine_similarity DESC;
```

Now:

```text
larger value
=
more similar
```

This is often easier for humans to interpret.

---

# 25. Real Embeddings in PostgreSQL

EmbeddingGemma produces vectors with 768 dimensions.

Therefore our real document table will contain:

```sql
VECTOR(768)
```

Create:

```text
src/03_init_db.py
```

```python
import psycopg
from pgvector.psycopg import register_vector


DB_URL = (
    "postgresql://"
    "rag_user:rag_password"
    "@localhost:5432/"
    "rag_course"
)


with psycopg.connect(
    DB_URL,
    autocommit=True
) as conn:

    conn.execute(
        "CREATE EXTENSION IF NOT EXISTS vector"
    )

    register_vector(conn)

    conn.execute(
        "DROP TABLE IF EXISTS documents"
    )

    conn.execute(
        """
        CREATE TABLE documents (
            id BIGSERIAL PRIMARY KEY,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            embedding VECTOR(768) NOT NULL
        )
        """
    )


print("Database initialized.")
```

Run:

```bash
python src/03_init_db.py
```

The Python `pgvector` package provides Psycopg integration for registering and transferring vector values between Python and PostgreSQL.

---

# 26. Our Small Knowledge Base

We will now create a small set of technical documents.

Create:

```text
src/04_index_documents.py
```

Start with:

```python
documents = [
    {
        "title": "Python asyncio",
        "content": (
            "Python's asyncio library coordinates coroutines "
            "using an event loop. Tasks can yield control while "
            "waiting for I/O, allowing other tasks to run."
        )
    },

    {
        "title": "JavaScript Event Loop",
        "content": (
            "JavaScript uses an event loop to coordinate "
            "asynchronous operations and execute queued callbacks."
        )
    },

    {
        "title": "FastAPI",
        "content": (
            "FastAPI is a Python framework for building web APIs. "
            "It supports asynchronous request handlers using "
            "async and await."
        )
    },

    {
        "title": "PostgreSQL Transactions",
        "content": (
            "PostgreSQL transactions group multiple database "
            "operations into a single atomic unit of work."
        )
    },

    {
        "title": "PostgreSQL Indexes",
        "content": (
            "Database indexes can improve query performance by "
            "allowing PostgreSQL to find rows without scanning "
            "the entire table."
        )
    },

    {
        "title": "MongoDB",
        "content": (
            "MongoDB stores information as flexible "
            "document-like records rather than rows in "
            "traditional relational tables."
        )
    },

    {
        "title": "React",
        "content": (
            "React applications are built from components. "
            "Components can manage state and render user "
            "interfaces when data changes."
        )
    },

    {
        "title": "Redux Toolkit",
        "content": (
            "Redux Toolkit provides utilities for managing "
            "shared application state in JavaScript applications."
        )
    },

    {
        "title": "Docker",
        "content": (
            "Docker packages applications and their dependencies "
            "into containers that can run consistently across "
            "different environments."
        )
    },

    {
        "title": "REST API",
        "content": (
            "REST APIs expose resources through HTTP endpoints "
            "and commonly use methods such as GET, POST, PUT, "
            "PATCH, and DELETE."
        )
    }
]
```

---

# 27. Indexing

In vector-search terminology, **indexing documents** usually means preparing them for later retrieval.

At a high level:

```text
documents
   ↓
embedding model
   ↓
embeddings
   ↓
database
```

For each document we need to store:

```text
title
content
embedding
```

Add the following code:

```python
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
```

Generate embeddings in one batch:

```python
texts = [
    document["content"]
    for document in documents
]

response = ollama.embed(
    model=MODEL,
    input=texts
)

embeddings = response["embeddings"]
```

Now store them:

```python
with psycopg.connect(
    DB_URL,
    autocommit=True
) as conn:

    register_vector(conn)

    for document, embedding in zip(
        documents,
        embeddings
    ):
        conn.execute(
            """
            INSERT INTO documents (
                title,
                content,
                embedding
            )
            VALUES (%s, %s, %s)
            """,
            (
                document["title"],
                document["content"],
                Vector(embedding)
            )
        )


print(
    f"Indexed {len(documents)} documents."
)
```

Run:

```bash
python src/04_index_documents.py
```

---

# 28. What Is Stored in the Database?

Open PostgreSQL:

```bash
docker compose exec postgres \
  psql -U rag_user -d rag_course
```

Run:

```sql
SELECT
    id,
    title,
    LEFT(content, 60)
FROM documents;
```

The table now contains ordinary relational data:

```text
id
title
content
```

plus:

```text
embedding
```

We can verify the vector dimensions:

```sql
SELECT
    title,
    vector_dims(embedding)
FROM documents;
```

The result should contain:

```text
768
```

for every document.

---

# 29. From User Query to Query Vector

Suppose the user asks:

```text
How can a Python program do other work while waiting for network operations?
```

The query must go through **the same embedding model**:

```text
user query
    ↓
embeddinggemma
    ↓
query vector
```

Then:

```text
query vector
    ↓
compare with document vectors
    ↓
nearest documents
```

This is semantic retrieval.

---

# 30. Implement Semantic Search

Create:

```text
src/05_search.py
```

```python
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


def create_embedding(text: str) -> Vector:
    response = ollama.embed(
        model=MODEL,
        input=text
    )

    return Vector(
        response["embeddings"][0]
    )


def semantic_search(
    query: str,
    limit: int = 3
):
    query_embedding = create_embedding(query)

    with psycopg.connect(DB_URL) as conn:

        register_vector(conn)

        result = conn.execute(
            """
            SELECT
                title,
                content,
                embedding <=> %s
                    AS cosine_distance
            FROM documents
            ORDER BY embedding <=> %s
            LIMIT %s
            """,
            (
                query_embedding,
                query_embedding,
                limit
            )
        )

        return result.fetchall()
```

Add:

```python
query = (
    "How can a Python program do other work "
    "while waiting for network operations?"
)

results = semantic_search(query)

print(f"\nQuery: {query}\n")

for index, row in enumerate(
    results,
    start=1
):
    title, content, distance = row

    similarity = 1 - distance

    print(f"{index}. {title}")
    print(f"   Similarity: {similarity:.4f}")
    print(f"   {content}")
    print()
```

Run:

```bash
python src/05_search.py
```

The `Python asyncio` document should normally appear among the most relevant results.

Notice that the user does not need to use the exact words:

```text
asyncio
coroutine
event loop
```

Semantic search can retrieve the document based on meaning.

---

# 31. The Complete Search Pipeline

We have now implemented:

```text
User Question
      │
      ▼
Embedding Model
      │
      ▼
Query Vector
      │
      ▼
PostgreSQL + pgvector
      │
      ▼
Cosine Distance
      │
      ▼
Top K Nearest Vectors
      │
      ▼
Relevant Documents
```

This pipeline is called **retrieval**.

Retrieval is one of the core parts of RAG.

---

# 32. What Does Top K Mean?

A vector search normally returns several nearest documents.

For example:

```text
K = 3
```

means:

```text
return the 3 nearest results
```

Example:

```text
Query
  │
  ├── document A
  ├── document B
  └── document C
```

In our function:

```python
semantic_search(
    query,
    limit=3
)
```

the `limit` argument controls the value of `K`.

Choosing the correct value is important in RAG.

Too small:

```text
important context may be missed
```

Too large:

```text
irrelevant information may be included
```

We will investigate this problem more deeply in the next lesson.

---

# 33. Experiment 1

Run the following query:

```text
How can I make database queries faster?
```

Which document should be retrieved?

Expected concept:

```text
PostgreSQL Indexes
```

Now try:

```text
How can I group several database changes so that
either all changes succeed or none of them do?
```

Expected concept:

```text
PostgreSQL Transactions
```

Notice that the wording can be very different from the stored document.

---

# 34. Experiment 2

Try:

```text
I need a database where records do not have to follow
a traditional table structure.
```

Which stored document should be most relevant?

Expected concept:

```text
MongoDB
```

Again, the query does not need to contain the word:

```text
MongoDB
```

---

# 35. Experiment 3 — Compare Keyword and Semantic Search

Consider:

```text
How can Python avoid blocking while several operations
are waiting for external resources?
```

Try a keyword search:

```sql
SELECT title, content
FROM documents
WHERE content ILIKE '%avoid blocking%';
```

It will probably return no rows.

Now use:

```python
semantic_search(...)
```

Semantic search can still retrieve information related to `asyncio`.

This demonstrates the fundamental difference:

```text
Keyword Search

query words
   ↓
matching words


Semantic Search

query meaning
   ↓
similar meaning
```

---

# 36. Similarity Is Not Understanding

It is important not to overestimate embeddings.

A vector database does not truly "understand" text in the human sense.

It performs mathematical search over representations produced by an embedding model.

The result depends on:

* the embedding model;
* the input text;
* the language;
* the domain;
* how documents are split;
* the similarity metric;
* the number of returned results.

Semantic search is powerful, but it is not perfect.

---

# 37. Distance vs Similarity

Remember this distinction.

### Cosine distance

With pgvector:

```sql
embedding <=> query_embedding
```

Smaller is better:

```text
0.1 → closer

0.8 → farther
```

### Cosine similarity

```text
1 - cosine_distance
```

Larger is better:

```text
0.9 → closer

0.2 → farther
```

Therefore these two queries are conceptually equivalent:

```sql
ORDER BY embedding <=> query_embedding
```

ascending,

and:

```sql
ORDER BY
    1 - (embedding <=> query_embedding)
DESC
```

The first form is normally preferred for nearest-neighbor search.

---

# 38. Exact vs Approximate Search

Our current query:

```sql
ORDER BY embedding <=> query_embedding
LIMIT 3;
```

uses exact nearest-neighbor search when no approximate vector index is involved.

pgvector supports both:

```text
Exact Nearest Neighbor Search
```

and:

```text
Approximate Nearest Neighbor Search
```

By default, pgvector performs exact nearest-neighbor search. Approximate indexes trade some recall for better performance on large datasets. pgvector currently supports HNSW and IVFFlat indexes.

Conceptually:

```text
EXACT SEARCH

check all required candidates
       ↓
most accurate result
       ↓
can become expensive at large scale
```

versus:

```text
APPROXIMATE SEARCH

use a specialized index
       ↓
search fewer candidates
       ↓
much faster at scale
       ↓
may occasionally miss the exact nearest result
```

For our ten-document dataset, an approximate index is unnecessary.

---

# 39. HNSW Preview

A commonly used pgvector index is HNSW.

For cosine distance:

```sql
CREATE INDEX documents_embedding_hnsw
ON documents
USING hnsw (
    embedding vector_cosine_ops
);
```

pgvector describes HNSW as a multilayer graph-based index and notes that it generally provides a strong speed/recall trade-off, although index creation uses additional time and memory.

We will not optimize vector indexes in this lesson.

For now, understand only the architecture:

```text
small dataset
    ↓
exact search


large dataset
    ↓
possibly HNSW / IVFFlat
    ↓
approximate search
```

---

# 40. Why Store Vectors in PostgreSQL?

A dedicated vector database is not always required.

pgvector lets us combine:

```text
SQL
+
relational data
+
metadata
+
vector search
```

For example, imagine:

```text
documents

id
company_id
category
language
created_at
content
embedding
```

We could search semantically while also applying ordinary SQL conditions:

```text
Find documents that:

company_id = 15

AND

language = 'en'

AND

are semantically related to the question
```

This ability becomes especially useful in real RAG applications.

---

# 41. What We Have Built

At this point we have a working **semantic search engine**.

It can:

1. receive text;
2. generate an embedding;
3. store embeddings in PostgreSQL;
4. generate an embedding for a query;
5. compare the query with stored vectors;
6. return the most relevant documents.

Architecture:

```text
             INDEXING

Documents
    │
    ▼
EmbeddingGemma
    │
    ▼
Embeddings
    │
    ▼
PostgreSQL
  + pgvector


              SEARCH

User Query
    │
    ▼
EmbeddingGemma
    │
    ▼
Query Embedding
    │
    ▼
pgvector
    │
    ▼
Nearest Documents
```

---

# 42. Is This RAG Yet?

Not yet.

We have implemented:

```text
R = Retrieval
```

but not:

```text
AG = Augmented Generation
```

Currently our application returns relevant documents.

A complete RAG pipeline will do something like:

```text
User Question
      ↓
Semantic Search
      ↓
Relevant Documents
      ↓
Add documents to LLM context
      ↓
LLM
      ↓
Generated Answer
```

That is the subject of the next lesson.

---

# 43. Why We Are Not Using LangChain Yet

LangChain can automate many of the operations implemented in this lesson.

Eventually we will be able to write much less infrastructure code.

However, before using an abstraction such as LangChain, it is important to understand what happens underneath it.

Today we implemented:

```text
embed()
store()
search()
```

ourselves.

When LangChain later performs these operations, we will know what those abstractions represent.

---

# 44. Key Terms

### Embedding

A numerical vector representation of data such as text.

---

### Embedding Model

A model that converts input data into embeddings.

Example:

```text
embeddinggemma
```

---

### Vector

An ordered collection of numbers.

Example:

```text
[0.12, -0.41, 0.07]
```

---

### Dimensions

The number of values in a vector.

Example:

```text
[0.1, 0.2, 0.3]
```

has three dimensions.

---

### Semantic Search

Searching according to meaning rather than only matching exact words.

---

### Cosine Similarity

A metric that compares the direction of two vectors.

Higher similarity generally means the vectors are more similar.

---

### Cosine Distance

A distance derived from cosine similarity:

```text
cosine_distance =
1 - cosine_similarity
```

Lower distance means vectors are closer.

---

### Vector Database / Vector Store

A system capable of storing vectors and performing similarity search over them.

---

### pgvector

A PostgreSQL extension that provides vector data types and vector similarity operations.

---

### Nearest Neighbor Search

Finding vectors that are closest to a query vector.

---

### Top K

The number of nearest results returned by a search.

---

### Retrieval

The process of finding information relevant to a query.

---

# 45. In-Class Exercise

Extend the current knowledge base with at least **five new documents**.

Choose topics that you already understand.

For example:

```text
Git
Docker
HTTP
Node.js
Express
Python
React
MongoDB
PostgreSQL
Linux
```

Then create five questions that do **not** simply copy words from the documents.

Example:

Document:

```text
Docker containers package software together with
the libraries and dependencies required to run it.
```

Do not ask:

```text
What do Docker containers package?
```

Instead ask something semantically related:

```text
How can I make an application run with the same
dependencies on different machines?
```

For every query:

1. retrieve the top 3 documents;
2. display cosine similarity;
3. decide whether the ranking is reasonable;
4. explain any unexpected result.

---

# 46. Homework

## Semantic Search Mini Project

Create a small semantic search application **without LangChain**.

### Requirements

Create a dataset containing at least:

```text
30–50 text records
```

The dataset can contain:

* technical documentation;
* product descriptions;
* FAQ entries;
* course materials;
* movie descriptions;
* book descriptions;
* support articles;
* recipes;
* travel information;
* another domain of your choice.

---

## Database

Use:

```text
PostgreSQL
+
pgvector
```

running in Docker.

Each record should contain at least:

```text
id
title
content
embedding
```

You may add additional fields.

For example:

```text
category
language
source
created_at
```

---

## Embeddings

Use:

```text
Ollama
+
embeddinggemma
```

Generate embeddings for all records and store them in PostgreSQL.

---

## Search

The program should accept a user query:

```text
Search: How can I improve database query performance?
```

and return the top results:

```text
1. PostgreSQL Indexes
   similarity: ...

2. Query Optimization
   similarity: ...

3. Database Performance
   similarity: ...
```

---

## Required Functionality

Implement at least:

```python
create_embedding(text)
```

```python
index_documents(documents)
```

```python
semantic_search(query, limit)
```

The value of:

```text
limit / top K
```

must be configurable.

---

## Comparison

For at least three queries, compare:

```text
keyword search
```

with:

```text
semantic search
```

Find at least one example where semantic search successfully retrieves a useful document even though the query uses different words.

---

## Restrictions

Do **not** use:

```text
LangChain
```

Do **not** use an LLM to generate answers.

The purpose of the assignment is to understand the retrieval layer itself.

---

# 47. Lesson Summary

Traditional search often works like:

```text
words
 ↓
matching words
```

Semantic search works differently:

```text
text
 ↓
embedding model
 ↓
vector
```

Documents become vectors:

```text
Document A → Vector A
Document B → Vector B
Document C → Vector C
```

The user's query also becomes a vector:

```text
Question
   ↓
Embedding Model
   ↓
Query Vector
```

Then pgvector finds the nearest document vectors:

```text
Query Vector
     ↓
Vector Similarity Search
     ↓
Relevant Documents
```

The complete system built in this lesson is:

```text
                  SEMANTIC SEARCH

                    User Query
                        │
                        ▼
                 EmbeddingGemma
                        │
                        ▼
                   Query Vector
                        │
                        ▼
               PostgreSQL + pgvector
                        │
                        ▼
                Cosine Distance
                        │
                        ▼
                Top K Documents
```

This retrieval mechanism will become the foundation of our RAG application.

In the next lesson:

```text
retrieval
    +
LLM
    =
RAG
```

---

# References

* Ollama — Embeddings documentation.
* Ollama — Generate Embeddings API.
* Ollama — EmbeddingGemma model information.
* pgvector — official project documentation.
* pgvector-python — Psycopg integration.
