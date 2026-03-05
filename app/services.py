from __future__ import annotations

import os

from dotenv import load_dotenv
from openai import OpenAI
from openai import OpenAIError

load_dotenv()

DEFAULT_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")


def generate_response(message: str) -> str:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("Missing OPENAI_API_KEY in environment variables.")

    client = OpenAI(api_key=api_key)

    try:
        response = client.responses.create(
            model=DEFAULT_MODEL,
            input=message,
        )
        return response.output_text or ""
    except OpenAIError as exc:
        raise RuntimeError(f"OpenAI API error: {exc}") from exc
