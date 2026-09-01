import json
import time
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

EVALUATION_FILE = (
    BASE_DIR
    / "data"
    / "evaluation"
    / "evaluation_questions.json"
)


def load_evaluation_questions():
    with open(EVALUATION_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def is_relevant(result, evaluation_item):
    return (
        result["filename"]
        == evaluation_item["relevant_document"]
        and
        result["page"]
        == evaluation_item["relevant_page"]
    )


def recall_at_k(results, evaluation_item, k=5):

    top_k_results = results[:k]

    for result in top_k_results:

        if is_relevant(result, evaluation_item):
            return 1

    return 0


def reciprocal_rank(results, evaluation_item):

    for rank, result in enumerate(
        results,
        start=1
    ):

        if is_relevant(result, evaluation_item):
            return 1 / rank

    return 0


def evaluate_method(
    evaluation_questions,
    search_function,
    k=5
):

    recall_scores = []
    reciprocal_ranks = []
    latencies = []

    for evaluation_item in evaluation_questions:

        question = evaluation_item["question"]

        start_time = time.perf_counter()

        results = search_function(
            question,
            top_k=k
        )

        end_time = time.perf_counter()

        latency_ms = (
            end_time - start_time
        ) * 1000

        recall = recall_at_k(
            results,
            evaluation_item,
            k
        )

        rr = reciprocal_rank(
            results,
            evaluation_item
        )

        recall_scores.append(recall)
        reciprocal_ranks.append(rr)
        latencies.append(latency_ms)

    return {
        "recall_at_5": (
            sum(recall_scores)
            / len(recall_scores)
        ),
        "mrr": (
            sum(reciprocal_ranks)
            / len(reciprocal_ranks)
        ),
        "average_latency_ms": (
            sum(latencies)
            / len(latencies)
        )
    }