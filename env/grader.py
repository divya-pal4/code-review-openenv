TASK_EXPECTED_KEYWORDS = {
    "task_1": ["readability", "spacing"],
    "task_2": ["division by zero", "error handling"],
    "task_3": ["inefficient", "loop", "pythonic"],
}

# Open interval (0, 1) — endpoints 0.0 and 1.0 are rejected by task validation.
MIN_SCORE = 0.05
MAX_SCORE = 0.95


def grade(action, state):
    review = action.get("review_comment", "").lower()
    task_id = state.get("task_id") or "task_1"

    expected = TASK_EXPECTED_KEYWORDS.get(task_id, ["readability"])
    if not expected:
        expected = ["readability"]

    matched = sum(1 for kw in expected if kw in review)

    raw_score = matched / len(expected)

    # penalty
    if len(review.strip()) < 5:
        raw_score -= 0.15

    score = max(MIN_SCORE, min(MAX_SCORE, raw_score))
    # Guard floats that round to 0.0 / 1.0 at boundaries
    score = max(MIN_SCORE, min(MAX_SCORE, float(score)))

    return float(score)
