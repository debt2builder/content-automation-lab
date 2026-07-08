import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = "Content Automation Lab"

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")