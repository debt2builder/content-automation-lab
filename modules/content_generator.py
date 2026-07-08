import google.generativeai as genai

from modules.config import GEMINI_API_KEY
from modules.prompts import get_content_prompt

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel(
    "gemini-3.5-flash"
)

def generate_content(topic):

    prompt = get_content_prompt(topic)

    response = model.generate_content(prompt)

    return response.text