from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from env.environment import CodeReviewEnv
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
        "reward": 0.0,
        "done": False,
        "info": {}
    }


@app.post("/step")
def step(action: Action):
    obs, reward, done, info = env.step(action.model_dump())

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
