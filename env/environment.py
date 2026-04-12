from env.models import Observation, Action


class CodeReviewEnv:
    def __init__(self):
        self.tasks = [
            {
                "id": "task_0",
                "code": "def add(a,b): return a+b",
                "difficulty": "easy",
                "expected": ["readability", "spacing"]
            },
            {
                "id": "task_1",
                "code": "def divide(a,b): return a/b",
                "difficulty": "medium",
                "expected": ["division by zero", "error handling"]
            },
            {
                "id": "task_2",
                "code": "def process(data):\n for i in range(len(data)):\n  print(data[i])",
                "difficulty": "hard",
                "expected": ["inefficient", "loop", "pythonic"]
            }
        ]

        self.current_task_index = -1
        self.current_task = None
        self.done = False

    def reset(self):
        # Ensure ALL tasks are visited one by one
        self.current_task_index = (self.current_task_index + 1) % len(self.tasks)
        self.current_task = self.tasks[self.current_task_index]

        self.done = False

        return Observation(
            code=self.current_task["code"],
            feedback=""
        ).dict()

    def step(self, action: dict):
        action_obj = Action(**action)
        review = action_obj.review_comment.lower()

        expected = self.current_task["expected"]

        matched = sum(1 for k in expected if k in review)

        ratio = matched / len(expected)

        # ✅ threshold based reward (no exact 0 or 1)
        if ratio == 0:
            score = 0.1
        elif ratio == 1:
            score = 0.9
        else:
            score = 0.3 + 0.4 * ratio   # keeps value safely in mid-range

        # penalty for weak answers
        if len(review.strip()) < 5:
            score -= 0.1

        # final clamp
        score = max(0.05, min(0.95, score))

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
                "task_id": self.current_task["id"],
                "difficulty": self.current_task["difficulty"],
                "matched": matched,
                "total_keywords": len(expected)
            }
        )

    def state(self):
        return {
            "code": self.current_task["code"] if self.current_task else "",
            "done": self.done
        }
