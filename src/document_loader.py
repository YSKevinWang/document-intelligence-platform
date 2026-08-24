from pathlib import Path
import pymupdf

SUPPORTED_FILE_TYPES = {".txt", ".pdf"}

#error handling ==========================================================
def validate_file(file_path: Path) -> None:
    """Validate that a document exists and uses a supported type."""
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if not file_path.is_file():
        raise ValueError(f"Path is not a file: {file_path}")

    if file_path.suffix.lower() not in SUPPORTED_FILE_TYPES:
        raise ValueError(
            f"Unsupported file type: {file_path.suffix}. "
            f"Supported types: {sorted(SUPPORTED_FILE_TYPES)}"
        )


def has_extractable_text(document_pages: list[dict]) -> bool:
    """Return True when at least one page contains visible text."""
    return any(page["text"].strip() for page in document_pages)


#file handling =============================================================
def load_text_file(file_path: Path) -> list[dict]:
    """Load a text file using the project's standard document format."""
    text = file_path.read_text(encoding="utf-8")

    return [
        {
            "filename": file_path.name,
            "file_type": file_path.suffix.lower(),
            "page_number": 1,
            "text": text,
        }
    ]



def load_pdf_file(file_path: Path) -> list[dict]:
    """Extract text and page numbers from a PDF."""
    pages = [] #list to contain page contents

    with pymupdf.open(file_path) as document:
        for page_index, page in enumerate(document):
            #page_index: page number
            #page: page content
            text = page.get_text("text")

            pages.append(
                {
                    "filename": file_path.name,
                    "file_type": file_path.suffix.lower(),
                    "page_number": page_index + 1,
                    "text": text,
                }
            )

    return pages



def load_document(file_path: Path) -> list[dict]:
    """Load a supported document based on its file extension."""
    validate_file(file_path)
    file_type = file_path.suffix.lower()

    if file_type == ".txt":
        return load_text_file(file_path)

    if file_type == ".pdf":
        return load_pdf_file(file_path)

    raise ValueError(f"Unsupported file type: {file_type}")

# document summary =============================================================
def create_document_summary(
    file_path: Path,
    document_pages: list[dict],
) -> dict:
    """Create summary statistics for a loaded document."""
    full_text = "\n".join(page["text"] for page in document_pages)

    pages_with_text = sum(
        1 for page in document_pages if page["text"].strip()
    )

    return {
        "filename": file_path.name,
        "file_type": file_path.suffix.lower(),
        "file_size_bytes": file_path.stat().st_size,
        "page_count": len(document_pages),
        "pages_with_text": pages_with_text,
        "character_count": len(full_text),
        "word_count": len(full_text.split()),
    }


def print_document_summary(summary: dict) -> None:
    """Print a readable document-processing summary."""
    print("Document Processing Summary")
    print("---------------------------")
    print(f"Filename: {summary['filename']}")
    print(f"File type: {summary['file_type']}")
    print(f"File size: {summary['file_size_bytes']} bytes")
    print(f"Pages or sections: {summary['page_count']}")
    print(f"Pages with text: {summary['pages_with_text']}")
    print(f"Characters extracted: {summary['character_count']}")
    print(f"Words extracted: {summary['word_count']}")
    print("Status: Success")

def main() -> None:
    base_dir = Path(__file__).resolve().parent.parent
    file_path = base_dir / "data" / "raw" / "sample_report.pdf"

    try:
        document_pages = load_document(file_path)

        if not has_extractable_text(document_pages):
            raise ValueError(
                "The document contains no extractable text. "
                "It may be empty or scanned."
            )

        print("Document loaded successfully.")

    except (FileNotFoundError, ValueError, OSError) as error:
        print(f"Document processing failed: {error}")

if __name__ == "__main__":
    main()