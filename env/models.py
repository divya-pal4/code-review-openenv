"""Data models."""
from pydantic import BaseModel

class Observation(BaseModel):
    code: str

class Action(BaseModel):
    type: str  # review / refactor / finish
    content: str

class Reward(BaseModel):
    score: float
