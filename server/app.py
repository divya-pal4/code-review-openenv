from fastapi import FastAPI
from pydantic import BaseModel
from env.environment import CodeReviewEnv

app = FastAPI()

env = CodeReviewEnv()


class Action(BaseModel):
    review_comment: str


class ResetRequest(BaseModel):
    task_id: str = "task_1"


@app.post("/reset")
def reset(req: ResetRequest):
    obs = env.reset(task_id=req.task_id)

    return {
        "observation": obs,
        "reward": 0.5,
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
