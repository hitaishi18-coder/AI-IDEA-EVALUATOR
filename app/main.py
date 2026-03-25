# STEP 7: FastAPI Entry Point (Application ko chalane wala rasta)
# This is the main file that starts the web server.
# Is file se hamara web server start hota hai aur API endpoints expose hote hain.

from fastapi import FastAPI
from pydantic import BaseModel
from app.agent import run_agent

# Initialize FastAPI App (App ko initialize karein)
app = FastAPI(title="AI Idea Evaluator")

# Request Body Structure (Data bhejne ka tarika)
class IdeaRequest(BaseModel):
    problem: str
    idea: str
    user_id: str = "default_user"

# Test route (Checking if API is alive)
@app.get("/")
def root():
    # Simple welcome message.
    # Check karne ke liye ki server sahi se chal raha hai ya nahi.
    return {"message": "AI Idea Evaluator is running perfectly!"}

# Main Evaluation Route (Asli kaam yahan hota hai)
@app.post("/evaluate")
def evaluate_idea(data: IdeaRequest):
    # This route calls the agent to process the user's idea.
    # Ye endpoint hamare Agent ko trigger karta hai.
    return run_agent(data.problem, data.idea, data.user_id)

# How to run:
# Command: uvicorn app.main:app --reload

