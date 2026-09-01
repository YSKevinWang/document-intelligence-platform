import json
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


BASE_DIR = Path(__file__).resolve().parent.parent

EMBEDDINGS_PATH = (BASE_DIR/ "data"/ "processed"/ "chunks_with_embeddings.json")


model = SentenceTransformer("all-MiniLM-L6-v2")


def load_chunks():
    with open(EMBEDDINGS_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def semantic_search(query, chunks, top_k=5):

    query_embedding = model.encode([query])

    chunk_embeddings = np.array([chunk["embedding"] for chunk in chunks])

    similarities = cosine_similarity(query_embedding,chunk_embeddings)[0]

    ranked_indices = similarities.argsort()[::-1]

    results = []

    for index in ranked_indices[:top_k]:

        result = {
            "filename": chunks[index]["filename"],
            "page": chunks[index]["page_number"],
            "text": chunks[index]["text"],
            "score": float(similarities[index]),
        }

        results.append(result)

    return results


if __name__ == "__main__":

    chunks = load_chunks()

    query = input("Enter your search query: ")

    results = semantic_search(query, chunks)

    print("\nTop results:\n")

    for rank, result in enumerate(results, start=1):

        print(
            f"{rank}. {result['filename']} "
            f"- Page {result['page']} "
            f"- Score: {result['score']:.3f}"
        )

        print(result["text"])
        print("-" * 70)