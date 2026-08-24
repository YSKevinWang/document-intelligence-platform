import re
from pathlib import Path
from document_loader import load_document


def clean_text(text: str) -> str:
    """Clean common whitespace problems in extracted document text."""
    cleaned_text = text

    #Replace tab characters with spaces
    cleaned_text = cleaned_text.replace("\t", " ")

    # Remove spaces before line breaks
    cleaned_text = re.sub(r" +\n", "\n", cleaned_text)

    #Replace repeated spaces with one space
    cleaned_text = re.sub(r"[ ]{2,}", " ", cleaned_text)

    #Limit three or more consecutive line breaks to two
    cleaned_text = re.sub(r"\n{3,}", "\n\n", cleaned_text)

    #Remove unnecessary whitespace from the beginning and end
    cleaned_text = cleaned_text.strip()

    return cleaned_text

def clean_document_pages(document_pages: list[dict]) -> list[dict]:
    """Clean every page while preserving its metadata."""
    cleaned_pages = []

    for page in document_pages:
        cleaned_page = page.copy()
        cleaned_page["text"] = clean_text(page["text"])
        cleaned_pages.append(cleaned_page)

    return cleaned_pages


#temporary, main for testing, remember to delete

def main() -> None:
    base_dir = Path(__file__).resolve().parent.parent
    file_path = base_dir / "data" / "raw" / "messy_report.pdf"

    raw_pages = load_document(file_path)
    cleaned_pages = clean_document_pages(raw_pages)

    print("Raw:")
    print(repr(raw_pages[0]["text"][:500]))

    print("\nCleaned:")
    print(repr(cleaned_pages[0]["text"][:500]))
    for page in cleaned_pages:
        print(f"\nPage {page['page_number']}")
        print(repr(page["text"]))

if __name__ == "__main__":
    main()