---
title: Code Review OpenEnv
emoji: 🤖
colorFrom: blue
colorTo: green
sdk: docker
app_file: app.py
pinned: false
---

# Code Review OpenEnv

> An intelligent, gym-style environment for training and evaluating AI agents on real-world code review tasks - built on the OpenEnv framework.

---

## What is this?

Most AI benchmarks test reasoning in isolation. Code review requires **both** - you need to *understand* what the code is doing, *identify* what's broken or suboptimal, and *communicate* that clearly to a developer.

This project wraps that challenge into a structured, reproducible RL environment. Agents interact with a code review loop: they receive a snippet, submit a review comment, and get scored based on the quality of their feedback and whether the implied fix would actually pass tests.

It's designed to simulate what a junior-to-mid engineer does every day - and to be a hard benchmark for language model agents trying to do the same.

---

## Motivation

Code review is one of the highest-leverage activities in software engineering. It catches bugs before they ship, enforces standards, and spreads knowledge across teams. Yet it's also one of the most cognitively demanding tasks - requiring context, judgment, and clear communication simultaneously.

Training agents to do this well has real downstream value:

- Developer tooling that flags issues before human review
- Automated refactor suggestions grounded in correctness, not just style
- A challenging testbed for evaluating multi-step reasoning in LLMs

This environment provides a clean, repeatable way to run that evaluation.

---

## Environment Design

### Observation Space

Each step, the agent receives:

| Field | Type | Description |
|---|---|---|
| `code` | `string` | A Python code snippet to review |
| `context` | `string` (optional) | Additional task description or constraints |
| `task_id` | `int` | Which task is currently active (1–3) |

### Action Space

The agent submits a single structured action:

```json
{
  "review_comment": "string"
}
```

The comment should describe the issue found and suggest how to fix it. The grader evaluates both the explanation and the implied correctness of the suggestion.

### Reward Function

```
reward = 0.4 × explanation_score + 0.6 × test_pass_ratio
```

- **explanation_score** - Semantic quality of the review: Does it correctly identify the issue? Is the feedback actionable?
- **test_pass_ratio** - If the implied fix were applied, how many test cases would pass?

Reward range: `0.0 → 1.0`

---

## Tasks

The environment ships with three tasks of increasing difficulty.

### Task 1 - Easy

A simple Python function with surface-level issues: inconsistent naming, missing docstring, poor formatting. The agent needs to identify these and suggest clean alternatives.

Expected score range: `0.8 – 1.0`

### Task 2 - Medium

A function with a latent bug — a division-by-zero error that only triggers on certain inputs. The agent must identify the failure case and propose appropriate error handling.

Expected score range: `0.7 – 0.9`

### Task 3 - Hard

An inefficient algorithm for duplicate detection running at O(n²). The agent needs to recognize the complexity issue and suggest an O(n) alternative using a hash-based approach.

Expected score range: `0.6 – 0.8`

---

## API Reference

The environment exposes a REST API. It's hosted on Hugging Face Spaces and can also be run locally via Docker.

### Reset

Initializes the environment and loads Task 1.

```bash
curl -X POST https://divya-pall-code-review-openenv.hf.space/reset
```

### Step

Submit a review comment and receive the next observation + reward.

```bash
curl -X POST https://divya-pall-code-review-openenv.hf.space/step \
  -H "Content-Type: application/json" \
  -d '{"review_comment": "The function does not handle division by zero. Add a guard clause at the top."}'
```

### State

Fetch the current environment state without taking an action.

```bash
curl https://divya-pall-code-review-openenv.hf.space/state
```

---

## Running Baseline Inference

To run the included baseline agent locally:

```bash
python inference.py
```

The baseline uses the configured model (see Environment Variables) to generate review comments and steps through all three tasks. Output follows this format:

```
[START]
[STEP] {"task": 1, "reward": 0.91, "comment": "..."}
[STEP] {"task": 2, "reward": 0.78, "comment": "..."}
[STEP] {"task": 3, "reward": 0.64, "comment": "..."}
[END]
```

---

## Running Locally with Docker

```bash
docker build -t code-review-env .
docker run -p 7860:7860 code-review-env
```

The environment will be available at `http://localhost:7860`.

---

## Environment Variables

Set these in your Hugging Face Space secrets or local `.env` file:

| Variable | Description |
|---|---|
| `API_BASE_URL` | Base URL for the model API (e.g., `https://openrouter.ai/api/v1`) |
| `MODEL_NAME` | Model identifier (e.g., `openai/gpt-3.5-turbo`) |
| `HF_TOKEN` | Your Hugging Face token for authenticated access |

---

## Project Structure

```
code-review-env/
│
├── env/
│   ├── environment.py     # Core env loop (reset, step, state)
│   ├── models.py          # Observation and action schemas
│   ├── tasks.py           # Task definitions and code snippets
│   └── grader.py          # Reward computation logic
│
├── inference.py           # Baseline agent runner
├── app.py                 # FastAPI server entrypoint
├── openenv.yaml           # OpenEnv manifest
├── Dockerfile
├── requirements.txt
└── README.md
```

---

## Deployment

| | |
|---|---|
| **Live Environment** | https://divya-pall-code-review-openenv.hf.space |
| **Source Code** | https://github.com/divya-pal4/code-review-openenv |

---

## Notes on Grading

The grader does not do exact string matching. Explanation quality is evaluated semantically - a comment that correctly identifies the root cause and proposes a valid fix will score well even if the wording differs from a reference answer. Test pass ratio is computed by extracting the implied fix from the review comment and running it against a hidden test suite.

This makes the benchmark resistant to prompt hacking while remaining interpretable.
