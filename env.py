from models import Observation, Action, Reward

class CodeReviewEnv:
    def __init__(self):
        self.code = ""
        self.done = False

    def reset(self):
        self.code = "def add(a,b): return a+b"
        self.done = False

        return Observation(code=self.code, feedback="")

    def step(self, action: dict):
        action_obj = Action(**action)

        # simple grading logic (you can improve later)
        if "good" in action_obj.review_comment.lower():
            score = 1.0
        elif "improve" in action_obj.review_comment.lower():
            score = 0.5
        else:
            score = 0.0

        self.done = True

        obs = Observation(code=self.code, feedback=action_obj.review_comment)
        reward = Reward(score=score)

        return {
            "observation": obs.dict(),
            "reward": reward.dict(),
            "done": self.done,
            "info": {}
        }

    def state(self):
        return {"code": self.code, "done": self.done}
