from fastapi import FastAPI
from pydantic import BaseModel
from env.environment import CodeReviewEnv

app = FastAPI()

# Initialize environment
env = CodeReviewEnv()



class Action(BaseModel):
    review_comment: str



# MUST be POST (OpenEnv requirement)
@app.post("/reset")
def reset():
    obs = env.reset()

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
    return {
        "message": "Code Review OpenEnv Running",
        "endpoints": {
            "POST /reset": "Start new task",
            "POST /step": "Take action",
            "GET /state": "Get current state"
        }
    }

import uvicorn

def main():
    uvicorn.run("server.app:app", host="0.0.0.0", port=7860)


if __name__ == "__main__":
    main()

