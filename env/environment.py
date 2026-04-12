from env.models import Observation

class CodeReviewEnv:
    def __init__(self):
        self.tasks = {
            "task_1": {
                "id": "task_1",
                "code": "def add(a,b): return a+b",
                "difficulty": "easy"
            },
            "task_2": {
                "id": "task_2",
                "code": "def divide(a,b): return a/b",
                "difficulty": "medium"
            },
            "task_3": {
                "id": "task_3",
                "code": "def process(data):\n for i in range(len(data)):\n  print(data[i])",
                "difficulty": "hard"
            }
        }

        self.current_task = None
        self.done = False

    def reset(self, task_id="task_1"):
        if task_id not in self.tasks:
            task_id = "task_1"

        self.current_task = self.tasks[task_id]
        self.done = False

        return Observation(
            code=self.current_task["code"],
            feedback=""
        ).dict()

    def step(self, action: dict):
        review = action.get("review_comment", "")

        # dummy reward (real grading via grader.py)
        score = 0.5
        score = max(0.05, min(0.95, score))

        self.done = True

        obs = Observation(
            code=self.current_task["code"],
            feedback=review
        )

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
            "task_id": self.current_task["id"] if self.current_task else "task_1",
            "done": self.done
        }
