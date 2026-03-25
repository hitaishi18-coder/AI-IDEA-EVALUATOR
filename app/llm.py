# STEP 3: LLM Connection (AI se baat cheet shuru karein)
# This file handles the communication with the LLM.
# Is file se hum AI (Large Language Model) se connect karte hain.

from openai import OpenAI
from app.config import OPENAI_API_KEY, OPENAI_BASE_URL

# Initialize the OpenAI Client (AI model ko start karne ke liye client)
client = OpenAI(
    api_key=OPENAI_API_KEY,
    base_url=OPENAI_BASE_URL
)

def call_llm(prompt:str):
    # Sends the prompt to AI and gets back the answer.
    # Ye function hamari likhi hui prompt ko AI ke paas bhejta hai.
    response = client.chat.completions.create(
        model="openrouter/auto",
        messages=[
            {"role":"system", "content":"you are an expert startup evaluator"},
            {"role":"user", "content":prompt}
        ],
        temperature=0.3 
    )
    output = response.choices[0].message.content

    # Cleaning unwanted text before "Feasibility" (AI kabhi faltu text de deta hai usey delete karne ke liye)
    start_index = output.find("Feasibility:")

    if start_index != -1 :
        output = output[start_index:]

    return output.strip()

def parse_output(output: str):
    # Converts AI text into structured JSON format.
    # AI ke response (text) ko JSON/Python format mein convert karne ke liye.
    lines = output.split("\n")

    data = {
        "feasibility": None,
        "innovation": None,
        "impact": None,
        "overall": None,
        "suggestions": []
    }

    for line in lines:
        if "Feasibility:" in line:
            data["feasibility"] = int(line.split(":")[1].strip().replace("%",""))
        elif "Innovation:" in line:
            data["innovation"] = int(line.split(":")[1].strip().replace("%",""))
        elif "Impact:" in line:
            data["impact"] = int(line.split(":")[1].strip().replace("%",""))
        elif "Overall:" in line:
            data["overall"] = int(line.split(":")[1].strip().replace("%",""))
        elif line.strip().startswith(("1.", "2.", "3.")):
            suggestion = line.split(".", 1)[1].strip()
            data["suggestions"].append(suggestion)

    return data

# Temporary test block (Testing ke liye logic)
if __name__ == "__main__":
    from app.prompts import build_prompts
    
    prompt = build_prompts(
        "Reduce food waste in restaurants",
        "An app connecting restaurants with NGOs"
    )

    result = call_llm(prompt)
    print(result)
    print(parse_output(result))