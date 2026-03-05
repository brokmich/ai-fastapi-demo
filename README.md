# AI FastAPI Demo

Simple REST API built with FastAPI to explore AI-driven workflows and backend development.

## Tech Stack

- Python
- FastAPI
- REST APIs

## Features

- POST /chat endpoint
- Request/response validation
- OpenAI-powered response generation
- Clean project structure

## Environment variables

Create a `.env` file with:

```bash
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4o-mini
```

`OPENAI_MODEL` is optional and defaults to `gpt-4o-mini`.

## How to run

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```
