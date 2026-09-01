import json
from pathlib import Path

from semantic_search import load_chunks, semantic_search


BASE_DIR = Path(__file__).resolve().parent.parent

QUESTIONS_PATH = (
    BASE_DIR
    / "data"
    / "evaluation"
    / "qa_test_questions.json"
)


def load_questions() -> list[dict]:

    with open(
        QUESTIONS_PATH,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def evaluate_threshold(
    questions: list[dict],
    chunks: list[dict],
    threshold: float
) -> dict:

    correct_decisions = 0
    answered = 0
    refused = 0

    for item in questions:

        results = semantic_search(
            query=item["question"],
            chunks=chunks,
            top_k=5
        )

        highest_score = results[0]["score"]

        system_answerable = (
            highest_score >= threshold
        )

        actually_answerable = (
            item["answerable"]
        )

        if system_answerable:
            answered += 1
        else:
            refused += 1

        if (
            system_answerable
            == actually_answerable
        ):
            correct_decisions += 1

    total = len(questions)

    return {
        "threshold": threshold,
        "answered": answered,
        "refused": refused,
        "decision_accuracy": (
            correct_decisions / total
        )
    }


if __name__ == "__main__":

    chunks = load_chunks()
    questions = load_questions()

    thresholds = [
        0.20,
        0.30,
        0.35,
        0.40,
        0.50,
        0.60
    ]

    for threshold in thresholds:

        result = evaluate_threshold(
            questions=questions,
            chunks=chunks,
            threshold=threshold
        )

        print(result)