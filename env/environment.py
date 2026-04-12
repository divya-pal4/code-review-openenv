from env.models import Observation, Action

TASKS = {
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


class CodeReviewEnv:
    def __init__(self):
        self.task_ids = list(TASKS.keys())
        self.index = 0
        self.current_task = None
        self.done = False

    def reset(self, task_id=None):
        if task_id and task_id in TASKS:
            self.current_task = TASKS[task_id]
        else:
            self.current_task = TASKS[self.task_ids[self.index]]
            self.index = (self.index + 1) % len(self.task_ids)

        self.done = False

        return Observation(
            code=self.current_task["code"],
            feedback=""
        ).dict()

    def step(self, action: dict):
        action_obj = Action(**action)

        self.done = True

        obs = Observation(
            code=self.current_task["code"],
            feedback=action_obj.review_comment
        )

        # ⚠️ IMPORTANT: reward handled by grader, not here
        return (
            obs.dict(),
            0.5,  # dummy safe value (will be overridden by grader)
            self.done,
            {
                "task_id": self.current_task["id"],
                "difficulty": self.current_task["difficulty"]
            }
        )

    def state(self):
        return {
            "code": self.current_task["code"] if self.current_task else "",
            "done": self.done,
            "task_id": self.current_task["id"] if self.current_task else ""
        }
