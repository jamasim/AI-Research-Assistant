import os
import time
from google import genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing in .env file")

client = genai.Client(api_key=api_key)


def conduct_research(topic):

    prompt = f"""
    You are a professional AI Research Assistant.

    Conduct research on this topic: {topic}

    Provide the response in this structure:

    1. Research Title
    2. Introduction
    3. Background
    4. Key Findings
    5. Important Concepts
    6. Conclusion
    7. Further Research Questions

    Instructions:
    - Use clear and simple English.
    - Provide informative content.
    - Do not invent references or sources.
    - Mention if information needs verification.
    """

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            if response.text:
                return response.text

            return "Research error: AI returned an empty response."

        except Exception as e:
            error_message = str(e)

            if attempt < 2 and (
                "503" in error_message
                or "UNAVAILABLE" in error_message
                or "429" in error_message
            ):
                print(f"Temporary AI server issue. Retrying ({attempt + 1}/2)...")
                time.sleep(2 ** (attempt + 1))
            else:
                return f"Research error: {error_message}"

    return "Research error: Unable to generate the report after 3 attempts."