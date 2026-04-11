import os
import requests
from dotenv import load_dotenv
from openai import OpenAI

# Load env
load_dotenv()

API_BASE = os.getenv("API_BASE_URL")
MODEL = os.getenv("MODEL_NAME")
TOKEN = os.getenv("HF_TOKEN")

# OpenAI client (required by hackathon)
client = OpenAI(
    base_url=API_BASE,
    api_key=TOKEN
)

SPACE_URL = "https://divya-pall-code-review-openenv.hf.space"


def call_llm(prompt):
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"


print("[START]")

# Run 3 tasks
for task_id in range(3):

    # RESET
    res = requests.post(f"{SPACE_URL}/reset")
    obs = res.json()
    code = obs.get("observation", {}).get("code", "")

    print(f"[STEP] {{\"action\": \"reset\", \"task_id\": {task_id}}}")

    # REVIEW STEP
    review_prompt = f"""
You are a senior software engineer.

Review this code:
{code}

List issues clearly.
"""

    review_output = call_llm(review_prompt)

    print(f"[STEP] {{\"action\": \"review\", \"task_id\": {task_id}, \"output\": \"{review_output[:200]}\"}}")

    # REFACTOR STEP
    refactor_prompt = f"""
Fix this code:
{code}

Return improved version.
"""

    refactor_output = call_llm(refactor_prompt)

    print(f"[STEP] {{\"action\": \"refactor\", \"task_id\": {task_id}, \"output\": \"{refactor_output[:200]}\"}}")

    # FINISH STEP
    action = {
        "review_comment": review_output
    }

    step_res = requests.post(f"{SPACE_URL}/step", json=action)
    result = step_res.json()

    reward = result.get("reward", 0)

    print(f"[STEP] {{\"action\": \"finish\", \"task_id\": {task_id}, \"reward\": {reward}}}")

print("[END]")
