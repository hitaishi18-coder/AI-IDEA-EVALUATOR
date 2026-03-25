# STEP 2: Prompt Engineering (Dimaag ka framework tayyar karna)
# Defining how the AI should think and respond.
# AI ko instructions is file se milti hain.

def build_prompts(problem:str, idea:str):
    # This building function creates a structured prompt for the LLM.
    # Ye function AI ke liye pura prompt (instructions) tyar karta hai.
    return f"""
    You are an expert startup and hackathon idea evaluator. Analyze the following:
    
Problem:
{problem}

Idea:
{idea}

Evaluate based on :
1. Feasibility (0-100)
2. Innovation (0-100)
3. Impact (0-100)

Then provide :
- Overall Score (0-100)
- 3 clear suggestions to improve the idea


FORMAT:

Feasibility: <number>
Innovation: <number>
Impact: <number>
Overall: <number>

Suggestions:
1. <short sentence>
2. <short sentence>
3. <short sentence>
"""

