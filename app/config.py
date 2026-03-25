# STEP 1: Configuration Setup (Sabse pehle variables set karein)
# This file handles API keys and environment variables. 
# Is file mein hum API keys aur environmental variables ko define karte hain.

import os 
from dotenv import load_dotenv

# Load .env file (Ye .env file se keys load karta hai)
load_dotenv()

# API Keys for OpenAI/OpenRouter (LLM access ke liye keys)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL")