
import os
import json

from typing import List
from pydantic import BaseModel, Field, ConfigDict
from groq import Groq
from dotenv import load_dotenv, find_dotenv

from prompts import build_email_prompt


# Load environment variables first.
env_path = find_dotenv(usecwd=True)

if not env_path:
    raise FileNotFoundError(".env file not found.")

load_dotenv(env_path, override=True)


class EmailOutput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    subject: str = Field(min_length=5, max_length=200)
    body: str = Field(min_length=30)
    personalisation_points: List[str] = Field(min_length=1)

    subject_a: str = Field(min_length=5, max_length=200)
    subject_b: str = Field(min_length=5, max_length=200)


# Read the API key from .env.
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY is missing. Check your .env file."
    )

client = Groq(api_key=api_key)

MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")


def generate_email(
    contact_name,
    company,
    industry,
    research_notes
):
    prompt = build_email_prompt(
        contact_name,
        company,
        industry,
        research_notes
    )

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a professional B2B sales email writer. "
                    "Return one complete valid JSON object only. "
                    "Include all five required fields: subject, body, "
                    "personalisation_points, subject_a, subject_b. "
                    "Do not use Markdown code fences. "
                    "Never invent prospect facts."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        response_format={"type": "json_object"},
        temperature=0.2,
        max_tokens=1800
    )

    content = response.choices[0].message.content

    if not content:
        raise ValueError("Groq returned an empty response.")

    try:
        result = json.loads(content)
        validated_email = EmailOutput.model_validate(result)

    except Exception as error:
        raise ValueError(
            f"Email JSON validation failed: {error}"
        ) from error

    return validated_email
