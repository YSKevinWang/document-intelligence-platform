from pathlib import Path

from document_loader import load_document


def main() -> None:
    base_dir = Path(__file__).resolve().parent.parent
    file_path = base_dir / "data" / "raw" / "sample_report.pdf"

    pages = load_document(file_path)

    for page in pages:
        print("=" * 60)
        print(f"Page {page['page_number']}")
        print("=" * 60)

        # repr() makes invisible characters easier to notice.
        print(repr(page["text"][:1000]))
        print()


if __name__ == "__main__":
    main()