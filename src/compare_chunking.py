from pathlib import Path
from statistics import mean

from document_chunker import chunk_document_pages
from document_loader import load_document
from text_cleaner import clean_document_pages


def summarize_chunks(
    chunks: list[dict],
    chunk_size: int,
    chunk_overlap: int,
) -> dict:
    """Create statistics for one chunking configuration."""
    chunk_lengths = [
        chunk["character_count"]
        for chunk in chunks
    ]

    return {
        "chunk_size": chunk_size,
        "chunk_overlap": chunk_overlap,
        "chunk_count": len(chunks),
        "average_characters": round(mean(chunk_lengths), 2),
        "smallest_chunk": min(chunk_lengths),
        "largest_chunk": max(chunk_lengths),
    }


def main() -> None:
    base_dir = Path(__file__).resolve().parent.parent
    input_path = base_dir / "data" / "raw" / "sample_report.pdf"

    raw_pages = load_document(input_path)
    cleaned_pages = clean_document_pages(raw_pages)

    configurations = [
        {"chunk_size": 300, "chunk_overlap": 0},
        {"chunk_size": 300, "chunk_overlap": 50},
        {"chunk_size": 500, "chunk_overlap": 100},
        {"chunk_size": 800, "chunk_overlap": 150},
    ]

    for configuration in configurations:
        chunks = chunk_document_pages(
            document_pages=cleaned_pages,
            chunk_size=configuration["chunk_size"],
            chunk_overlap=configuration["chunk_overlap"],
        )

        summary = summarize_chunks(
            chunks=chunks,
            chunk_size=configuration["chunk_size"],
            chunk_overlap=configuration["chunk_overlap"],
        )

        print(summary)


if __name__ == "__main__":
    main()