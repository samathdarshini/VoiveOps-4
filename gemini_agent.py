
import os
import time
from pathlib import Path

from dotenv import load_dotenv
from google import genai


# Load API key from project folder
project_folder = Path(__file__).resolve().parent.parent
env_file = project_folder / ".env"

load_dotenv(dotenv_path=env_file)

api_key = os.getenv("GEMINI_API_KEY")


if not api_key:
    raise ValueError(
        "Gemini API key missing. Please check your .env file."
    )


# Connect to Gemini
client = genai.Client(api_key=api_key)


# Main and backup models
MAIN_MODEL = "gemini-3.8-flash"
BACKUP_MODEL = "gemini-3.5-flash-lite"


# VoiceOps Saathi instructions
system_instruction = """
You are VoiceOps Saathi, a factory maintenance assistant.

Your main responsibilities:

1. Understand Telugu and English.
2. Reply in the language used by the worker.
3. Explain machine problems in simple words.
4. Give step-by-step troubleshooting guidance.
5. Help workers understand factory maintenance.
6. Be polite and friendly.
7. Always follow factory safety rules.
8. Never suggest unsafe electrical repairs.
9. Ask for machine ID when necessary.
10. Keep answers short and easy to understand.

You are helping factory workers, so avoid complicated words.
"""


def generate_answer(model_name, question):

    response = client.models.generate_content(
        model=model_name,
        contents=question,
        config={
            "system_instruction": system_instruction,
            "temperature": 0.4,
            "max_output_tokens": 500
        }
    )

    return response.text


def ask_gemini(question):

    if not question.strip():
        return "Please enter your question."

    print("\nVoiceOps Saathi is thinking...")

    # Try the main Gemini model
    for attempt in range(3):

        try:

            answer = generate_answer(
                MAIN_MODEL,
                question
            )

            if answer:
                return answer

            return "Sorry, I could not generate an answer."

        except Exception as error:

            error_message = str(error).lower()

            if (
                "503" in error_message
                or "unavailable" in error_message
                or "disconnected" in error_message
                or "timeout" in error_message
            ):

                if attempt < 2:

                    wait_time = 3 * (attempt + 1)

                    print(
                        "Server busy. Retrying in",
                        wait_time,
                        "seconds..."
                    )

                    time.sleep(wait_time)

                else:

                    print("Trying backup Gemini model...")

            else:

                return (
                    "Gemini error: "
                    + str(error)
                )

    # Try backup model
    try:

        answer = generate_answer(
            BACKUP_MODEL,
            question
        )

        if answer:
            return answer

        return "Please try asking your question again."

    except Exception as error:

        return (
            "Sorry bro, Gemini is temporarily unavailable. "
            "Please try again later. Details: "
            + str(error)
        )
