from env.models import Observation, Action

class CodeReviewEnv:
    def __init__(self):
        self.tasks = {
            "task_1": {
                "id": "task_1",
                "code": "def add(a,b): return a+b",
            },
            "task_2": {
                "id": "task_2",
                "code": "def divide(a,b): return a/b",
            },
            "task_3": {
                "id": "task_3",
                "code": "def process(data):\n for i in range(len(data)):\n  print(data[i])",
            },
        }

        self.task_ids = list(self.tasks.keys())
        self.index = 0
        self.current_task = None
        self.done = False

    def reset(self, task_id=None):
        if task_id and task_id in self.tasks:
            self.current_task = self.tasks[task_id]
        else:
            self.current_task = self.tasks[self.task_ids[self.index % 3]]
            self.index += 1

        self.done = False

        return Observation(
            code=self.current_task["code"],
            feedback=""
        ).dict()

    def step(self, action: dict):
        action_obj = Action(**action)

        review = action_obj.review_comment.lower()

        # simple internal scoring (same logic as grader)
        expected_map = {
            "task_1": ["readability", "spacing"],
            "task_2": ["division by zero", "error handling"],
            "task_3": ["inefficient", "loop", "pythonic"],
        }

        expected = expected_map[self.current_task["id"]]
        matched = sum(1 for k in expected if k in review)

        raw = matched / len(expected)

        if len(review.strip()) < 5:
            raw -= 0.15

        score = max(0.05, min(0.95, raw))

        self.done = True

        obs = Observation(
            code=self.current_task["code"],
            feedback=action_obj.review_comment
        )

        return (
            obs.dict(),
            float(score),
            self.done,
            {
                "task_id": self.current_task["id"]
            }
        )

    def state(self):
        return {
            "task_id": self.current_task["id"] if self.current_task else "task_1",
            "done": self.done
        }
