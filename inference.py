from env.models import Observation, Action

class CodeReviewEnv:
    def __init__(self):
        self.tasks = [
            {
                "id": "task_easy",
                "code": "def add(a,b): return a+b",
                "difficulty": "easy",
                "expected": ["readability", "spacing"]
            },
            {
                "id": "task_medium",
                "code": "def divide(a,b): return a/b",
                "difficulty": "medium",
                "expected": ["division by zero", "error handling"]
            },
            {
                "id": "task_hard",
                "code": "def process(data):\n for i in range(len(data)):\n  print(data[i])",
                "difficulty": "hard",
                "expected": ["inefficient", "loop", "pythonic"]
            }
        ]

        self.index = 0
        self.current_task = None
        self.done = False

    def reset(self):
        self.current_task = self.tasks[self.index % 3]
        self.index += 1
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

        score = matched / len(expected)

        
        if len(review.strip()) < 5:
            score -= 0.2

        
        if score <= 0:
            score = 0.1
        elif score >= 1:
            score = 0.9

        self.done = True

        obs = Observation(
            code=self.current_task["code"],
            feedback=action_obj.review_comment
        )

        # ⚠️ RETURN FORMAT MUST MATCH EXACTLY
        return (
            obs.dict(),
            float(score),   
            self.done,
            {
                "task_id": self.current_task["id"],
                "difficulty": self.current_task["difficulty"]
            }
        )

    def state(self):
        return {
            "code": self.current_task["code"] if self.current_task else "",
            "done": self.done
        }
