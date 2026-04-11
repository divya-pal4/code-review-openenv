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
        review = action_obj.review_comment.lower()

        expected = self.current_task["expected"]

        score = 0.0
        matched = 0

        for keyword in expected:
            if keyword in review:
                matched += 1

        # partial reward
        score = matched / len(expected)

        # penalties
        if len(review) < 5:
            score -= 0.2

        score = max(0.0, min(1.0, score))

        self.done = True

        obs = Observation(
            code=self.current_task["code"],
            feedback=action_obj.review_comment
        )

        reward = Reward(score=score)

        return {
            "observation": obs.dict(),
            "reward": reward.dict(),
            "done": self.done,
            "info": {
                "difficulty": self.current_task["difficulty"],
                "matched": matched
            }
        }

    def state(self):
        return {
            "code": self.current_task["code"] if self.current_task else "",
            "done": self.done
        }
