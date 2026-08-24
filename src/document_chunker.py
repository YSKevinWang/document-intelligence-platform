#originally I wanted to use pages as chunks. But it is quite unreliable since pdfs can be different
#and we wouldnt know the page content layout, and it wouldnt be as accurate.


def chunk_text(
    text: str,
    chunk_size: int = 500,
    chunk_overlap: int = 100,
) -> list[str]:
    """Split text into overlapping fixed-size character chunks."""
    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")

    #create overlap so it preserve context
    if chunk_overlap < 0:
        raise ValueError("Chunk overlap cannot be negative.")

    if chunk_overlap >= chunk_size:
        raise ValueError(
            "Chunk overlap must be smaller than chunk size."
        )

    chunks = []
    step_size = chunk_size - chunk_overlap

    for start_index in range(0, len(text), step_size):
        end_index = start_index + chunk_size
        chunk = text[start_index:end_index].strip()

        if chunk:
            chunks.append(chunk)

        if end_index >= len(text):
            break

    return chunks

def chunk_document_pages(
    document_pages: list[dict],
    chunk_size: int = 500,
    chunk_overlap: int = 100,
) -> list[dict]:
    """Chunk cleaned document pages while preserving metadata."""
    document_chunks = []
    chunk_counter = 1

    for page in document_pages:
        page_chunks = chunk_text(
            text=page["text"],
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )

        for page_chunk_index, chunk_text_value in enumerate(
            page_chunks,
            start=1,
        ):
            document_chunks.append(
                {
                    "chunk_id": (
                        f"{page['filename']}_chunk_{chunk_counter:04d}"
                    ),
                    "filename": page["filename"],
                    "file_type": page["file_type"],
                    "page_number": page["page_number"],
                    "page_chunk_number": page_chunk_index,
                    "text": chunk_text_value,
                    "character_count": len(chunk_text_value),
                }
            )

            chunk_counter += 1

    return document_chunks