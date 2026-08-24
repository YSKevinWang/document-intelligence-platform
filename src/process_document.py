import json
from pathlib import Path

from document_chunker import chunk_document_pages
from document_loader import load_document
from text_cleaner import clean_document_pages


def save_chunks_to_json(
    chunks: list[dict],
    output_path: Path,
) -> None:
    """Save document chunks as readable UTF-8 JSON."""
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open(
        mode="w",
        encoding="utf-8",
    ) as output_file:
        json.dump(
            chunks,
            output_file,
            ensure_ascii=False,
            indent=2,
        )

        
def main() -> None:
    base_dir = Path(__file__).resolve().parent.parent

    input_path = (
        base_dir
        / "data"
        / "raw"
        / "sample_report.pdf"
    )

    output_path = (
        base_dir
        / "data"
        / "processed"
        / "document_chunks.json"
    )

    raw_pages = load_document(input_path)
    cleaned_pages = clean_document_pages(raw_pages)

    chunks = chunk_document_pages(
        document_pages=cleaned_pages,
        chunk_size=500,
        chunk_overlap=100,
    )

    save_chunks_to_json(
        chunks=chunks,
        output_path=output_path,
    )

    print("Document processing completed.")
    print(f"Input file: {input_path.name}")
    print(f"Pages processed: {len(raw_pages)}")
    print(f"Chunks created: {len(chunks)}")
    print(f"Output file: {output_path}")
    
if __name__ == "__main__":
    main()