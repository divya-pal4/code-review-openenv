from fastapi import FastAPI
from env import CodeReviewEnv

app = FastAPI()
env = CodeReviewEnv()

@app.get("/")
def home():
    return {"message": "Code Review OpenEnv Running!!"}

@app.api_route("/reset", methods=["GET", "POST"])
def reset():
    return env.reset()

@app.post("/step")
def step(action: dict):
    return env.step(action)

@app.get("/state")
def state():
    return env.state()
