# 🚀 Code Review Assistant (OpenEnv Environment)

## 🧠 Overview

This project implements a **real-world OpenEnv environment** simulating a **Code Review Assistant**, where an AI agent analyzes, reviews, and refactors code.

It mimics real developer workflows such as:

* Bug detection
* Code quality improvement
* Performance optimization

---

## 🎯 Problem Statement

Developers spend significant time reviewing code for:

* Bugs
* Poor structure
* Inefficiencies

This environment allows an AI agent to automate and learn this process.

---

## ⚙️ Environment Design

### 🔹 Observation Space

* Code snippet (Python)
* Task difficulty (easy / medium / hard)

---

### 🔹 Action Space

| Action   | Description             |
| -------- | ----------------------- |
| review   | Identify issues in code |
| refactor | Improve and fix code    |
| finish   | Submit final solution   |

---

### 🔹 Reward Function

```text
reward = 0.4 * explanation_score + 0.6 * test_pass_ratio
```

* ✅ Test-based grading (deterministic)
* ✅ Partial reward support
* ✅ Penalizes incorrect solutions

---

## 🧪 Tasks

### 🟢 Easy

* Simple function with style issues

### 🟡 Medium

* Buggy function (e.g., division by zero)

### 🔴 Hard

* Inefficient algorithm (O(n²) → optimized)

---

## 🤖 Agent Workflow

For each task:

1. Review code
2. Refactor code
3. Submit solution
4. Receive reward

---

## 📊 Output Format (STRICT)

```text
[START]
[STEP] {"action": "review", ...}
[STEP] {"action": "refactor", ...}
[STEP] {"action": "finish", "reward": ...}
[END]
```

---

## 📁 Project Structure

```
code-review-env/
│
├── env/
│   ├── environment.py
│   ├── tasks.py
│   ├── models.py
│
├── inference.py
├── openenv.yaml
├── Dockerfile
├── requirements.txt
├── README.md
```

---

## 🔐 Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure environment

```
API_BASE_URL=https://openrouter.ai/api/v1
MODEL_NAME=openai/gpt-3.5-turbo
HF_TOKEN=your_key
```

### 3. Run

```bash
python inference.py
```

---

## 🐳 Docker

```bash
docker build -t code-review-env .
docker run code-review-env
```

---

## 🌐 Hugging Face Deployment

* Docker-based Space
* Environment variables configured
* Public endpoint for evaluation

---

## ✅ Features

* Real-world task simulation
* Multi-step agent interaction
* Automated grading system
* OpenAI-compatible LLM integration
* OpenEnv compliant

---

## 🚀 Future Work

* AST-based grading
* Multi-language support (C++, Java)
* Advanced NLP scoring

---

## 🏁 Conclusion

This project demonstrates how AI agents can assist developers in real-world code review tasks using structured environments and automated evaluation.

