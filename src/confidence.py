def should_abstain(
    results: list[dict],
    threshold: float = 0.35
) -> bool:

    if not results:
        return True

    highest_score = results[0]["score"]

    return highest_score < threshold


def get_evidence_strength(
    results: list[dict],
    low_threshold: float = 0.35,
    high_threshold: float = 0.65
) -> str:

    if not results:
        return "none"

    highest_score = results[0]["score"]

    if highest_score < low_threshold:
        return "low"

    if highest_score < high_threshold:
        return "moderate"

    return "high"