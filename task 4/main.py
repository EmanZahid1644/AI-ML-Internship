import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise Exception("Google API key not found in .env file")

# Configure Gemini
genai.configure(api_key=api_key)

# Model (free + fast)
model = genai.GenerativeModel("gemini-2.5-flash")

def chatbot(question):
    prompt = f"""
You are a helpful medical assistant chatbot.

Rules:
- Give simple, safe, and clear answers
- Do NOT give dangerous medical instructions
- If serious symptoms are mentioned, suggest seeing a doctor
- Be friendly and easy to understand

User question: {question}
"""

    response = model.generate_content(prompt)
    return response.text

# Chat loop
while True:
    q = input("Ask: ")
    print(chatbot(q))