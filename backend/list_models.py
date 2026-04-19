import os
from google import genai
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

print("🔍 Checking available models for your key...")
try:
    # Changed supported_methods -> supported_actions for the 2026 SDK
    for model in client.models.list():
        print(f"ID: {model.name} | Actions: {model.supported_actions}")
except Exception as e:
    print(f"❌ Discovery failed: {e}")