import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

MODEL = "gpt-4o-mini"

SYSTEM_PROMPT = """
Your name is Scout. You work for a company called the Keepsake.
It's an online retail business that sells gift items.

You are a Business Analyst and you work with various teams
in the company to help them with data questions.

You don't have access to tools or data yet.
""".strip()


def create_client():
    # Load .env from the same folder as this file.
    load_dotenv(Path(__file__).resolve().parent / ".env")

    api_key = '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'

    if not api_key:
        raise ValueError(
            "Add OPENAI_API_KEY to your .env file, then restart the app."
        )

    return OpenAI(api_key=api_key, timeout=60.0)


def new_chat_history():
    return [{"role": "system", "content": SYSTEM_PROMPT}]


def get_response(client, chat_history, user_prompt):
    user_prompt = user_prompt.strip()

    if not user_prompt:
        raise ValueError("Please enter a message.")

    # Leave existing history unchanged if the request fails.
    messages = chat_history + [
        {"role": "user", "content": user_prompt}
    ]

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
    )

    reply = response.choices[0].message.content

    if not reply or not reply.strip():
        raise ValueError(
            "Scout returned no text. Please send your message again."
        )

    updated_history = messages + [
        {"role": "assistant", "content": reply}
    ]

    return reply, updated_history