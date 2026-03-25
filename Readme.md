# AI Idea Evaluator & Co-Pilot

Welcome to the **AI Idea Evaluator**, a sophisticated agentic AI system designed to analyze and score startup or hackathon ideas using a multi-layered approach.

> **"It's not just a chatbot; it's a decision-making engine."**

---

## Core Theory (Samajhte Hain Kaise Kaam Karta Hai)

This project uses four main pillars of modern AI development:

| Pillar | English Explanation | Hindi Explanation (Simple) |
| :--- | :--- | :--- |
| **LLM** | Large Language Model (e.g., GPT-4o) that predicts and generates text. | Ye AI ka dimaag hai jo text generate karta hai. |
| **Agent** | A system that uses LLMs as its engine to perform complex, multi-step tasks. | Agent ek manager ki tarah hai jo decide karta hai kab kya karna hai. |
| **Memory** | Storing past user interactions to provide contextual and personalized responses. | Purani baaton ko yaad rakhna taaki AI baar-baar wahi cheez na pooche. |
| **RAG** | Retrieval-Augmented Generation: Fetching real-world data to anchor the AI's response. | Bahar ki knowledge (Database) se data nikal kar AI ko dena. |

---

## Project Architecture (Kaisa Dikhta Hai Pura System)

```mermaid
graph TD
    User([User Input]) --> FastAPI[FastAPI Interface]
    FastAPI --> Agent[Agent.py - The Manager]
    Agent --> Memory[Mem0 - Past Interaction History]
    Agent --> RAG[Qdrant - Similar Idea Knowledge]
    Agent --> LLM[LLM - Final Analysis & Scoring]
    LLM --> JSON[Structured JSON Response]
```

---

## Step-by-Step Implementation (Kaise Banayein)

We have divided the project into **7 logical steps**. Har file ke top par Step Number likha hai.

### STEP 1: `app/config.py` - Setup
Sabse pehle variables set karein. Load your API keys from `.env`.
```python
# Keys setup karein
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
```

### STEP 2: `app/prompts.py` - Prompt Engineering
AI ko kaise behave karna hai, wo yahan define hota hai (Expert Evaluator Persona).

### STEP 3: `app/llm.py` - The Connection
Connecting your app to the LLM (OpenRouter/OpenAI) and parsing the "messy" AI output into clean Python data.

### STEP 4: `app/memory.py` - Adding Context
Using **Mem0** to store `user_id` based interactions. 
*Concept:* `memory.search()` finds what you told the AI yesterday.

### STEP 5: `app/rag.py` - Real-world Knowledge
Using **Qdrant Vector Database**. Hum ideas ko numbers (vectors) mein convert karke search karte hain.

### STEP 6: `app/agent.py` - The Logic Engine
Sare components ko jod kar flow banayein:
1. Fetch Memory (Memory)
2. Fetch RAG Data (RAG)
3. Analyze Problem (Analysis)
4. Evaluate with Context (Evaluation)
5. Store Memory for next time (Storage)

### STEP 7: `app/main.py` - The Entry Point
Exposing the functionality via **FastAPI** so a frontend can use it.

---

## Code Snippets (Core Logic)

### The Evaluation Logic
```python
combined_context = f"Past: {memory}\nSimilar: {rag}"
evaluation = evaluate_idea(combined_context, user_idea)
```

### RAG Search with Qdrant
```python
results = qdrant.query_points(
    collection_name="ideas",
    query=embed(query),
    limit=2
)
```

---

## Expected Output (Ye System Kya Deta Hai)

Inside your terminal/Postman, when you send an idea:
```json
{
  "problem_analysis": "An app addressing restaurant food waste and NGO coordination.",
  "evaluation": {
    "feasibility": 85,
    "innovation": 70,
    "impact": 95,
    "overall": 83
  },
  "suggestions": [
    "Partner with local logistics providers.",
    "Implement real-time notification for NGOs.",
    "Add tax-benefit tracking for restaurants."
  ],
  "similar_ideas": ["OLIO", "Too Good To Go"],
  "memory_used": "User previously suggested a drone-based delivery idea."
}
```

---

## How to Run (Kaise Chalayein)

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Setup Qdrant (Docker):**
   ```bash
   docker-compose up -d
   ```
3. **Initialize RAG Database:**
   ```bash
   python -m app.rag
   ```
4. **Start the API:**
   ```bash
   uvicorn app.main:app --reload
   ```

---

## Interview Pitch 

> *"I have built an **Agentic AI system** that evaluates startup ideas. Unlike a standard chatbot, my system uses a **Memory Layer (Mem0)** for personalization and a **RAG Pipeline (Qdrant)** to compare user ideas with real-world solutions. This reduces hallucinations and provides data-backed suggestions."*

---


### output 

<img width="1731" height="3805" alt="image" src="https://github.com/user-attachments/assets/d00916e9-ffc6-48c1-86ca-0d2951a9ed0b" />



### Developed with heart by AI Enthusiasts.


