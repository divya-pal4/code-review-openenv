print("[START]")
import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from env.environment import CodeReviewEnv


#Load environment variables
load_dotenv()

API_BASE = os.getenv("API_BASE_URL")
MODEL = os.getenv("MODEL_NAME")
TOKEN = os.getenv("HF_TOKEN")

#OpenAI client
client = OpenAI(
    base_url=API_BASE,
    api_key=TOKEN
)

# 🔹 LLM call function
def call_llm(prompt):
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"


# 🔹 Initialize environment
env = CodeReviewEnv()

print("[START]")

# 🔥 Run all tasks (easy, medium, hard)
tasks = [0, 1, 2]

for t in tasks:
    # Reset environment for each task
    obs = env.reset(task_id=t)

    # ------------------ STEP 1: REVIEW ------------------
    review_prompt = f"""
You are a senior software engineer.

Review this code:
{obs}

List all issues clearly.
"""

    review_result = call_llm(review_prompt)

    print("[STEP]",json.dumps({
        "action": "review",
        "task_id": t,
        "output": review_result[:500]
    }))

    # ------------------ STEP 2: REFACTOR ------------------
    refactor_prompt = f"""
You are a senior software engineer.

Fix and improve this code:
{obs}

Return only improved code.
"""

    refactor_result = call_llm(refactor_prompt)

    print("[STEP]", json.dumps({
        "action": "refactor",
        "task_id": t,
        "output": refactor_result[:500]
    }))

    # ------------------ STEP 3: FINISH ------------------
    action = {
        "type": "finish",
        "content": refactor_result
    }

    obs, reward, done, _ = env.step(action)

    print("[STEP]", json.dumps({
        "action": "finish",
        "task_id": t,
        "reward": reward
    }))

print("[END]")

import time
# Keep container alive for HF
while True:
    print("running...")
    time.sleep(30)
