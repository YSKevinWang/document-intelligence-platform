import json
from pathlib import Path

from sentence_transformers import SentenceTransformer

BASE_DIR = Path(__file__).resolve().parent.parent

CHUNKS_PATH = BASE_DIR / "data" / "processed" / "document_chunks.json"

OUTPUT_PATH = BASE_DIR / "data" / "processed" / "chunks_with_embeddings.json"


def load_chunks():
    with open(CHUNKS_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def generate_embeddings(chunks):
    model = SentenceTransformer("all-MiniLM-L6-v2") #current model as of 8/19/26. I may switch

    texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(texts)

    for chunk, embedding in zip(chunks, embeddings):
        chunk["embedding"] = embedding.tolist()

    return chunks


def save_chunks(chunks):
    with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
        json.dump(chunks, file, indent=2)


if __name__ == "__main__":
    chunks = load_chunks()

    print(f"Loaded {len(chunks)} chunks")

    chunks = generate_embeddings(chunks)

    save_chunks(chunks)

    print(f"Saved embeddings to: {OUTPUT_PATH}")