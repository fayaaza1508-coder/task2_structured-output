import os
from typing import Type

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, ValidationError

from schema import StudentProfile

load_dotenv()


def generate_student_profile(request: str, max_attempts: int = 3) -> StudentProfile:
    """
    Return a validated StudentProfile or raise an error.
    Invalid/missing model output is never returned to the caller.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "OPENAI_API_KEY is missing. Copy .env.example to .env "
            "and add your API key."
        )

    client = OpenAI(api_key=api_key)
    repair_note = ""

    for attempt in range(1, max_attempts + 1):
        prompt = (
            "Create a student profile using only details supplied by the user. "
            "If a field is unknown, use a reasonable placeholder only when "
            "the user explicitly asks you to generate an example. "
            "Follow the StudentProfile schema exactly.\n\n"
            f"User request: {request}\n"
            f"{repair_note}"
        )

        try:
            response = client.chat.completions.parse(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You produce accurate structured student profile data. "
                            "Never add fields outside the schema."
                        ),
                    },
                    {"role": "user", "content": prompt},
                ],
                response_format=StudentProfile,
            )

            message = response.choices[0].message
            if message.refusal:
                raise RuntimeError(f"The model refused the request: {message.refusal}")
            if message.parsed is None:
                raise ValueError("The model returned no parsed profile.")

            # Validate again at the application boundary before returning.
            return StudentProfile.model_validate(
                message.parsed.model_dump(), strict=True
            )

        except (ValidationError, ValueError) as exc:
            repair_note = (
                "\nYour previous response did not pass validation. "
                "Please correct it. Validation details: " + str(exc)
            )
            print(f"Attempt {attempt}/{max_attempts} failed validation: {exc}")

    raise RuntimeError(
        f"No valid StudentProfile was produced after {max_attempts} attempts."
    )
