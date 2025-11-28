import os
import json
from dotenv import load_dotenv
import requests

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {GROQ_API_KEY}",
    "Content-Type": "application/json"
}

def generate_response(persona_prompt, user_input):
    """
    This function sends a request to Groq API and returns the chatbot reply.
    """
    payload = {
        "model": "llama3-8b-8192",
        "messages": [
            {"role": "system", "content": persona_prompt},
            {"role": "user", "content": user_input}
        ],
        "temperature": 0.7
    }

    try:
        response = requests.post(GROQ_API_URL, headers=headers, json=payload)
        response_data = response.json()

        return response_data["choices"][0]["message"]["content"]
    except Exception as e:
        return f"Error: {str(e)}"


def save_journal(text):
    """
    Saves journal text to a local file so the user can keep track of emotions.
    """
    try:
        with open("mood_log.txt", "a", encoding="utf-8") as f:
            f.write(text + "\n\n")
        return True
    except Exception:
        return False


def analyze_mood(text):
    """
    Very simple emotion analyzer based on keywords.
    (This is optional and can be improved.)
    """

    text = text.lower()

    if any(word in text for word in ["happy", "great", "amazing", "good"]):
        return "Happy 😊"
    elif any(word in text for word in ["sad", "upset", "unhappy"]):
        return "Sad 😔"
    elif any(word in text for word in ["angry", "mad", "furious"]):
        return "Angry 😡"
    elif any(word in text for word in ["anxious", "nervous", "worried"]):
        return "Anxious 😰"
    elif any(word in text for word in ["calm", "relaxed", "peaceful"]):
        return "Calm 😌"
    elif any(word in text for word in ["tired", "exhausted", "sleepy"]):
        return "Tired 😴"
    else:
        return "Neutral 🙂"


# For debugging from terminal:
if __name__ == "__main__":
    print(generate_response("You are a friendly therapist.", "I feel anxious today."))
