from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from env.environment import CodeReviewEnv
from env.grader import grade
import uvicorn

app = FastAPI()
env = CodeReviewEnv()


class Action(BaseModel):
    review_comment: str


class ResetRequest(BaseModel):
    task_id: Optional[str] = None


@app.post("/reset")
def reset(req: Optional[ResetRequest] = None):
    task_id = "task_1"

    if req and req.task_id:
        task_id = req.task_id

    obs = env.reset(task_id)

    return {
        "observation": obs,
        # Must be strictly in (0, 1); grader scores apply on /step only.
        "reward": 0.5,
        "done": False,
        "info": {"task_id": env.state().get("task_id", "")},
    }


@app.post("/step")
def step(action: Action):
    payload = action.model_dump()
    obs, _dummy, done, info = env.step(payload)
    reward = grade(payload, env.state())

    return {
        "observation": obs,
        "reward": reward,
        "done": done,
        "info": info
    }


@app.get("/state")
def state():
    return env.state()


@app.get("/")
def root():
    return {"message": "Code Review OpenEnv Running"}


# ✅ REQUIRED FOR OPENENV VALIDATOR
def main():
    uvicorn.run("server.app:app", host="0.0.0.0", port=7860)


# ✅ MUST EXIST EXACTLY LIKE THIS
if __name__ == "__main__":
    main()

