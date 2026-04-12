from env.grader import grade as _grade


def grade(action, state=None):
    merged = dict(state or {})
    merged["task_id"] = "task_3"
    return _grade(action, merged)
