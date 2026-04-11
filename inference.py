import os
import json
import requests
from openai import OpenAI

# MUST use validator env vars
API_BASE = os.environ["API_BASE_URL"]
MODEL = os.environ["MODEL_NAME"]
API_KEY = os.environ["API_KEY"]

# OpenAI client (NO fallback)
client = OpenAI(
    base_url=API_BASE,
    api_key=API_KEY
)

SPACE_URL = os.getenv("SPACE_URL", "http://localhost:7860")


def call_llm(prompt):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content


print("[START]")

# Run EXACTLY 3 tasks
for task_id in range(1, 4):

    # RESET
    res = requests.post(f"{SPACE_URL}/reset", timeout=30)
    obs = res.json()
    code = obs.get("observation", {}).get("code", "")

    # PROMPT
    review_prompt = f"""
You are a senior software engineer.

Review this code:
{code}

List issues clearly.
"""

    # REAL LLM CALL (MANDATORY)
    review_output = call_llm(review_prompt)

    # STEP
    action = {
        "review_comment": review_output
    }

    step_res = requests.post(f"{SPACE_URL}/step", json=action, timeout=30)
    result = step_res.json()

    reward = float(result.get("reward", 0.5))

    # STRICT RANGE (0,1)
    if reward <= 0:
        reward = 0.05
    elif reward >= 1:
        reward = 0.95

    # REQUIRED FORMAT
    print(
        f"[STEP] {json.dumps({'task_id': task_id, 'reward': reward, 'output': review_output[:200]})}"
    )

print("[END]")
