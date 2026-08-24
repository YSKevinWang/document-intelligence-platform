import json
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


BASE_DIR = Path(__file__).resolve().parent.parent
CHUNKS_PATH = BASE_DIR / "data" / "processed" / "document_chunks_test1.json"


def load_chunks(file_path: Path) -> list[dict]:
    with open(file_path, "r", encoding="utf-8") as file:
        chunks = json.load(file)

    return chunks


def build_tfidf_index(chunks: list[dict]):
    chunk_texts = []

    for chunk in chunks:
        chunk_texts.append(chunk["text"])

    vectorizer = TfidfVectorizer()

    chunk_vectors = vectorizer.fit_transform(chunk_texts)

    return vectorizer, chunk_vectors

def vectorize_query(query: str, vectorizer):
    #query_vector

    return vectorizer.transform([query])


def calculate_similarity(query_vector, chunk_vectors):
    #similarity_scores

    return cosine_similarity(query_vector,chunk_vectors)[0]

def rank_chunks(similarity_scores,top_k: int = 5):
    #ranking the INDEX from highest to lowest
    ranked_indices = similarity_scores.argsort()[::-1]

    #top_indices

    return ranked_indices[:top_k]

def build_search_results(
    chunks: list[dict],
    similarity_scores,
    top_indices
) -> list[dict]:

    results = []

    for index in top_indices:
        chunk = chunks[index]

        result = {
            "filename": chunk["filename"],
            "page_number": chunk["page_number"],
            "chunk_id": chunk["chunk_id"],
            "score": float(
                similarity_scores[index]
            ),
            "text": chunk["text"],
        }

        results.append(result)

    return results


def search_chunks(query: str,chunks: list[dict],vectorizer,chunk_vectors,top_k: int = 5) -> list[dict]:

    query_vector = vectorize_query(query,vectorizer)

    similarity_scores = calculate_similarity(query_vector,chunk_vectors)

    top_indices = rank_chunks(similarity_scores,top_k)

    return build_search_results(chunks,similarity_scores,top_indices)





if __name__ == "__main__":
    chunks = load_chunks(
        CHUNKS_PATH
    )

    vectorizer, chunk_vectors = (
        build_tfidf_index(chunks)
    )

    query = input(
        "Enter your search query: "
    )

    results = search_chunks(
        query,
        chunks,
        vectorizer,
        chunk_vectors,
        top_k=5
    )

    print(f"\nQuery: {query}")

    for rank, result in enumerate(
        results,
        start=1
    ):
        excerpt = result["text"][:300]

        print("\n" + "-" * 50)

        print(f"Result #{rank}")

        print(
            f"Filename: "
            f"{result['filename']}"
        )

        print(
            f"Page: "
            f"{result['page_number']}"
        )

        print(
            f"Chunk ID: "
            f"{result['chunk_id']}"
        )

        print(
            f"Score: "
            f"{result['score']:.4f}"
        )

        print("\nExcerpt:")

        print(excerpt)