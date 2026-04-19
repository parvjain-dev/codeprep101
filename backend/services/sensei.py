import os
import json
import time
from google import genai
from dotenv import load_dotenv

load_dotenv()

class Sensei:
    def __init__(self):
        self.client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        # Using the EXACT ID from your list_models output
        self.model_id = "gemini-flash-latest" 

    def grade_reflection(self, problem_desc, user_code, user_reflection):
        prompt = f"""
        You are a Senior Technical Interviewer. Return ONLY JSON.
        Problem: {problem_desc}
        Code: {user_code}
        Reflection: {user_reflection}
        Output: {{"clarity_score": float, "feedback": "string"}}
        """
        
        # Simple Retry Loop
        for attempt in range(2):
            try:
                response = self.client.models.generate_content(
                    model=self.model_id,
                    contents=prompt
                )
                return json.loads(response.text.strip().replace('```json', '').replace('```', ''))
            except Exception as e:
                if "429" in str(e):
                    print("🚫 Quota exceeded. Waiting 30 seconds to bypass the forge's cooldown...")
                    time.sleep(31) # Wait slightly longer than the 29s requested
                    continue
                print(f"Sensei Error: {e}")
                break
        
        return {"clarity_score": 0.3, "feedback": "Sensei is exhausted. Take a breath and retry."}