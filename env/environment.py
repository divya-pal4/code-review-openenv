from env.models import Observation, Action, Reward
import random


class CodeReviewEnv:
    def __init__(self):
        self.tasks = [
            {
                "code": "def add(a,b): return a+b",
                "difficulty": "easy",
                "expected": ["readability", "spacing"]
            },
            {
                "code": "def divide(a,b): return a/b",
                "difficulty": "medium",
                "expected": ["division by zero", "error handling"]
            },
            {
                "code": "def process(data):\n for i in range(len(data)):\n  print(data[i])",
                "difficulty": "hard",
                "expected": ["inefficient", "loop", "pythonic"]
            }
        ]
        self.current_task = None
        self.done = False

    def reset(self):
        self.current_task = random.choice(self.tasks)
        self.done = False

        return Observation(
            code=self.current_task["code"],
            feedback=""
        ).dict()

    def step(self, action: dict):
        action_obj = Action(**action)

        # FIXED: use correct field
        review = action_obj.content.lower()

        expected = self.current_task["expected"]

        matched = 0
        for keyword in expected:
            if keyword in review:
                matched += 1

        # reward calculation (partial credit)
        score = matched / len(expected)

        # penalty for poor input
        if len(review.strip()) < 5:
            score -= 0.2

        score = max(0.0, min(1.0, score))

        self.done = True

        obs = Observation(
            code=self.current_task["code"],
            feedback=action_obj.content
        )

        # ✅ IMPORTANT: return tuple (NOT dict)
        return (
            obs.dict(),
            score,
            self.done,
            {
                "difficulty": self.current_task["difficulty"],
                "matched": matched
            }
        )

    def state(self):
        return {
            "code": self.current_task["code"] if self.current_task else "",
            "done": self.done
        }
