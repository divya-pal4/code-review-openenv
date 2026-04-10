"""Environment definitions."""
from .tasks import TASKS

def run_tests(code, tests):
    try:
        local_env = {}
        exec(code, {}, local_env)

        for test in tests:
            exec(test, {}, local_env)

        return True
    except:
        return False


class CodeReviewEnv:
    def __init__(self):
        self.task = None

    def reset(self, task_id=0):
        self.task = TASKS[task_id]
        return self.task["code"]

    def step(self, action):
        done = False

        generated_code = action["content"]

        # 🔹 Test pass ratio
        passed = run_tests(generated_code, self.task["tests"])
        test_pass_ratio = 1.0 if passed else 0.0

        # 🔹 Explanation score (simple heuristic)
        explanation_score = 0.5  # improve later

        reward = 0.4 * explanation_score + 0.6 * test_pass_ratio

        if action["type"] == "finish":
            done = True

        return self.task["code"], reward, done, {}

    def state(self):
        return {
            "current_task": self.task
        }
