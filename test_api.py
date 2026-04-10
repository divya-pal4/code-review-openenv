import requests
import os
from dotenv import load_dotenv

print("START")

load_dotenv()

API_URL = os.getenv("API_BASE_URL")   # ✅ NO CONCAT
MODEL = os.getenv("MODEL_NAME")
TOKEN = os.getenv("HF_TOKEN")

print("API_URL:", API_URL)
print("MODEL:", MODEL)

headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
}

payload = {
    "model": MODEL,
    "messages": [
        {
            "role": "user",
            "content": "Review this code and suggest improvements:\n\n def add(a,b): return a+b"
        }
    ]
}

response = requests.post(API_URL, headers=headers, json=payload)

print("STATUS:", response.status_code)
print("RESPONSE:", response.text)

print("END")
