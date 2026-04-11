from pydantic import BaseModel
from typing import Dict, Any

class Observation(BaseModel):
    code: str
    feedback: str = ""

class Action(BaseModel):
    review_comment: str

class Reward(BaseModel):
    score: float
