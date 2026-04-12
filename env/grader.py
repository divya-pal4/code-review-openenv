TASK_EXPECTED_KEYWORDS = {
    "task_1": ["readability", "spacing"],
    "task_2": ["division by zero", "error handling"],
    "task_3": ["inefficient", "loop", "pythonic"],
}

MIN_SCORE = 0.05
MAX_SCORE = 0.95


def grade(action, state):
    review = action.get("review_comment", "").lower()
    task_id = state.get("task_id", "task_1")

    expected = TASK_EXPECTED_KEYWORDS.get(task_id, ["readability"])

    matched = sum(1 for kw in expected if kw in review)

    raw = matched / len(expected)

    # penalty for weak responses
    if len(review.strip()) < 5:
        raw -= 0.15

    # STRICT CLAMP (never 0 or 1)
    score = max(MIN_SCORE, min(MAX_SCORE, raw))

    return float(score)
