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
