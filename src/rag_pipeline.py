from semantic_search import load_chunks, semantic_search
from prompt_builder import build_prompt
from answer_generator import generate_answer
from confidence import should_abstain, get_evidence_strength


ABSTENTION_MESSAGE = (
    "The uploaded documents do not provide enough "
    "information to answer this question reliably."
)


def answer_question(
    question: str,
    chunks: list[dict],
    top_k: int = 5,
    confidence_threshold: float = 0.35
) -> dict:

    results = semantic_search(
        query=question,
        chunks=chunks,
        top_k=top_k
    )

    evidence_strength = get_evidence_strength(
        results
    )

    if should_abstain(
        results,
        threshold=confidence_threshold
    ):
        return {
            "question": question,
            "answer": ABSTENTION_MESSAGE,
            "evidence_strength": evidence_strength,
            "abstained": True,
            "sources": results
        }

    prompt = build_prompt(
        question=question,
        results=results
    )

    answer = generate_answer(prompt)

    return {
        "question": question,
        "answer": answer,
        "evidence_strength": evidence_strength,
        "abstained": False,
        "sources": results
    }


if __name__ == "__main__":

    chunks = load_chunks()

    question = input(
        "Ask a question about the document: "
    )

    result = answer_question(
        question=question,
        chunks=chunks
    )

    print("\nAnswer:\n")
    print(result["answer"])

    print(
        f"\nEvidence strength: "
        f"{result['evidence_strength']}"
    )

    print(
        f"Abstained: "
        f"{result['abstained']}"
    )

    print("\nSources:\n")

    for source in result["sources"]:

        print(
            f"{source['filename']} "
            f"- Page {source['page']} "
            f"- Score: {source['score']:.3f}"
        )

        print(source["text"][:300])
        print("-" * 70)