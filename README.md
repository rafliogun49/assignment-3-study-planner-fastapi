# Assignment 3 - Study Planner (FastAPI + OpenAI SDK)

A simple AI Study Planner app for bootcamp Assignment 3.

## What This App Does

- Serves a form at `GET /study/`
- Processes form input at `POST /study/`
- Supports 2 output modes:
  - `text`: markdown-style study plan rendered as HTML
  - `structured`: schema-validated plan rendered by sections
- Shows observability metadata:
  - model
  - latency (ms)
  - prompt/completion/total tokens
  - estimated cost (USD)

## Tech Stack

- FastAPI
- Jinja2 Templates
- OpenAI Python SDK
- OpenRouter
- Pydantic
- uv

## Project Structure

```txt
app/
  main.py
  modules/study/
    router.py
    prompt.py
    schemas.py
  utils/
    openai.py
    observability.py
templates/
  study_form.html
  study_result.html
```

## Setup

1. Install dependencies:
   ```bash
   uv sync
   ```
2. Create `.env`:
   ```env
   OPENROUTER_API_KEY=your_key_here
   ```
3. Run app:
   ```bash
   uv run uvicorn app.main:app --reload
   ```
4. Open in browser:
   - `http://127.0.0.1:8000/study/`

## Usage

1. Fill form values:
   - Topic/Goal
   - Days
   - Hours per day
   - Output mode (`text` or `structured`)
2. Submit form.
3. Review generated plan and observability section.

## Notes

- Cost estimation uses hardcoded model pricing from `app/utils/observability.py`.
- `.env` and `context/` are ignored in Git and will not be pushed.
