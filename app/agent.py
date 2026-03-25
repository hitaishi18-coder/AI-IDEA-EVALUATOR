# STEP 6: AI Agent Logic (Sare components ko jod kar Agent banayein)
# This is the "Brain" that manages the flow.
# Agent decide karta hai ki kab Memory karni hai aur kab RAG.

from app.llm import call_llm, parse_output
from app.memory import store_memory, get_memory
from app.rag import search_similar

# Function to analyze the problem (Problem ko samajhne ke liye)
def analyze_problem(problem: str):
    prompt = f"""Summarize the following problem in 2 concise lines.\nProblem: {problem}"""
    # AI se problem ka summary mangna.
    return call_llm(prompt)

# Function to evaluate the idea (Idea ko score karne ke liye)
def evaluate_idea(problem: str, idea: str):
    prompt = f"""
    You are a strict evaluator. 
    Problem: {problem}
    Idea: {idea}
    
    IMPORTANT: Provide scores between 0-100.
    Return ONLY in this format:
    Feasibility: <0-100>
    Innovation: <0-100>
    Impact: <0-100>
    Overall: <0-100>
    """
    raw_output = call_llm(prompt)

    try:
        # Parse text into dictionary (Text ko Python object mein convert karein)
        return parse_output(raw_output)
    except:
        # Fallback if AI fails (Agar AI error de toh default values return karein)
        return {"feasibility": 50, "innovation": 50, "impact": 50, "overall": 50}

# Function to generate suggestions (Improvement ke tareeke bitana)
def generate_suggestions(idea: str):
    prompt = f"Give exactly 3 short improvement suggestions for this idea: {idea}\nKeep them very short."
    output = call_llm(prompt)

    suggestions = []
    # Extract only lines starting with 1, 2, 3 (Line by line suggestions nikalna)
    for line in output.split("\n"):
        if line.strip().startswith(("1.", "2.", "3.")):
            suggestions.append(line.split(".", 1)[1].strip())
    return suggestions

# MAIN AGENT RUNNER (Ye hai agent ka main controller)
def run_agent(problem: str, idea: str, user_id: str = "default_user"):
    
    # --- LAYER 1: MEMORY (Past context check karein) ---
    past = get_memory(user_id, idea)
    memory_context = "\n".join(past) if past else ""

    # --- LAYER 2: RAG (Duniya ka similar data dhoondhein) ---
    similar_ideas = search_similar(idea)
    rag_context = "\n".join(similar_ideas) if similar_ideas else ""

    # --- LAYER 3: ANALYSIS (Problem ko analyze karein) ---
    analysis = analyze_problem(problem)

    # --- LAYER 4: EVALUATION (Idea ko score karein with context) ---
    # We combine Problem + Memory + RAG context for a better evaluation.
    # Hum problem aur retrieved data ko mila kar AI ko dete hain.
    combined_problem = f"{problem}\nPast: {memory_context}\nSimilar: {rag_context}"
    evaluation = evaluate_idea(combined_problem, idea)

    # --- LAYER 5: SUGGESTIONS ---
    suggestions = generate_suggestions(f"{idea}\nContext: {rag_context}")

    # --- LAYER 6: STORE MEMORY (Agli baar ke liye yaad rakhein) ---
    store_memory(user_id, f"Problem: {problem} Idea: {idea}")

    # Final Result Construction (Result return karein)
    return {
        "problem_analysis": analysis,
        "evaluation": evaluation,
        "suggestions": suggestions,
        "similar_ideas": similar_ideas,
        "memory_used": memory_context.strip()
    }