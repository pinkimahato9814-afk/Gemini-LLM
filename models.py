#API->models
from google import genai
import os

client = genai.Client(api_key = os.getenv('GEMINI_API_KEY'))

def llm_prompt(text):
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=text
)
    return response.text    