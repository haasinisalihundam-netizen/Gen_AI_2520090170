from pathlib import Path
import os

from dotenv import load_dotenv
from google import genai


# Step 1: Load environment variables
load_dotenv(dotenv_path=Path(__file__).with_name(".env"))


# Step 2: Read the API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY is missing. Check your .env file."
    )


# Step 3: Initialize Gemini client
client = genai.Client(api_key=api_key)


# Step 4: Define the prompt
prompt = "What is Artificial Intelligence? Explain in simple words."


# Step 5: Send the prompt to Gemini
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)


# Step 6: Display the response
print("\nLLM Response:")
print(response.text or "No text returned by the model.")