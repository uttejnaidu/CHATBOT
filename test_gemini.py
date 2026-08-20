import os
from dotenv import load_dotenv
from google import genai

load_dotenv(override=True)

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY is missing")

print("API key found:", True)
print("API key starts with:", api_key[:8])
print("API key length:", len(api_key))

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents="Say hello to my student assistant chatbot."
)

print("\nSUCCESS!")
print(response.text)