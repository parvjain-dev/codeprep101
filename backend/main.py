from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from services.executioner import Executioner
from services.sensei import Sensei

app = FastAPI(title="The Architect's Forge API")

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # For MVP development, we allow everything
    allow_methods=["*"],
    allow_headers=["*"],
)
# Initialize our services
executor = Executioner()
sensei = Sensei()

# Define the Submission Format
class Submission(BaseModel):
    problem_id: int
    code: str
    reflection: str
    uses_hint: bool = False

@app.post("/forge/submit")
async def submit_solution(data: Submission):
    # 1. THE EXECUTIONER PHASE (Body)
    # For MVP, we use hardcoded test inputs for the 'Array' world
    stdout, stderr, duration = executor.execute(data.code, "test_input_data")
    
    if stderr:
        return {"status": "failed", "error": stderr, "hp_loss": 10}

    # 2. THE SENSEI PHASE (Mind)
    # We pass the problem description and code to the AI
    verdict = sensei.grade_reflection(
        "Max Sum Subarray of size K", 
        data.code, 
        data.reflection
    )
    
    # 3. TRINITY CALCULATION (The Game Logic)
    clarity = verdict.get("clarity_score", 0.0)
    hp_recovery = int(clarity * 30) # High clarity heals you
    energy_loss = 25 if data.uses_hint else 0
    
    return {
        "status": "success",
        "metrics": {
            "clarity": clarity,
            "hp_change": hp_recovery,
            "energy_spent": energy_loss
        },
        "feedback": verdict.get("feedback")
    }