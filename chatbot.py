import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY is missing. Add it to your .env file."
    )

client = genai.Client(api_key=API_KEY)


def get_response(user_input):

    prompt = f"""
You are an AI-Powered Student Assistant.

Your job is to help students with:

1. Academic questions
2. Programming questions
3. Exam preparation
4. Study plans
5. Notes
6. Concept explanations
7. Quiz questions
8. Career guidance

Give clear, simple and student-friendly answers.

Student question:
{user_input}
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    return response.text