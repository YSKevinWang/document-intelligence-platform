def build_context(results: list[dict]) -> str:
    context_parts = []

    for index, result in enumerate(results, start=1):
        context_parts.append(
            f"""
Source {index}
Filename: {result["filename"]}
Page: {result["page"]}
Retrieval Score: {result["score"]:.4f}

{result["text"]}
""".strip()
        )

    return "\n\n".join(context_parts)


def build_prompt(
    question: str,
    results: list[dict]
) -> str:

    context = build_context(results)

    return f"""
You are a document question-answering assistant.

Use ONLY the supplied document context to answer the question.

Rules:
- Do not use outside knowledge.
- Do not make unsupported assumptions.
- Every factual claim must be supported by the supplied context.
- If the context is insufficient, say that the documents do not provide enough evidence.
- If sources disagree, clearly mention the disagreement.
- When possible, include the filename and page number of the supporting source.
- Do not invent citations.
- Keep the answer concise and directly relevant to the question.

DOCUMENT CONTEXT:

{context}

QUESTION:

{question}

ANSWER:
""".strip()