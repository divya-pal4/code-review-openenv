from env.models import Observation, Action, Reward
import random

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
        self.task_index = 0          # deterministic iteration, not random
        self.current_task = None
        self.done = False

    def reset(self):
        # Cycle through ALL tasks deterministically so each gets graded
        self.current_task = self.tasks[self.task_index % len(self.tasks)]
        self.task_index += 1
        self.done = False
        return Observation(
            code=self.current_task["code"],
            feedback=""
        ).dict()

    def step(self, action: dict):
        action_obj = Action(**action)
        review = action_obj.review_comment.lower()
        expected = self.current_task["expected"]

        matched = sum(1 for keyword in expected if keyword in review)

        # Base score: partial credit
        score = matched / len(expected)

        # Penalty for trivially short reviews
        if len(review.strip()) < 5:
            score -= 0.2

        # Strictly clamp to (0.0, 1.0) exclusive — never exactly 0 or 1
        score = max(0.05, min(0.95, score))

        self.done = True
        obs = Observation(
            code=self.current_task["code"],
            feedback=action_obj.review_comment
        )

        return (
            obs.dict(),
            float(score),          # ensure it's a Python float, not numpy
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
