# STEP 4: Memory System (User ki purani yaadein yaad rakhne ke liye)
# Using Mem0 to store past interactions.
# Hum user ke purane ideas is file ki help se store karte hain.

from mem0 import Memory

# Basic configuration for Memory (Memory ko configure karne ke liye basic settings)
config = {
    "version" : "v1",
}

# Initialize Mem0 (Memory system ko setup karein)
memory = Memory.from_config(config)

# Function to store memory (Idea aur user info ko save karein)
def store_memory(user_id: str, text: str):
    # Store the user's interaction text.
    # User ne jo problem-idea bataya hai usey database mein daalein.
    memory.add(text, user_id=user_id)

# Function to retrieve memory (Purani yaadein nikalne ke liye)
def get_memory(user_id:str, query: str):
    # Search for relevant context from past.
    # Kisi user ki purani information search karein query ke basis par.
    results = memory.search(query, user_id=user_id)
    return results