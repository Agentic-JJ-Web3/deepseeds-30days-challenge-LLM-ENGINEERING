import os
from dotenv import load_dotenv
from google import genai
from groq import Groq
from openai import OpenAI

# 1. Load environment variables from .env
load_dotenv()

def test_gemini():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("❌ Gemini API Key not found in .env")
        return

    try:
        client=genai.Client(api_key=api_key)
        model = "gemini-2.5-flash"
        response = client.models.generate_content(
            model=model,
            contents="Say Hello from Gemini in one sentence.")
        print(f"✅ Gemini Response: {response.text.strip()}")
    except Exception as e:
        print(f"❌ Gemini Error: {e}")

# def test_openai():
#     api_key = os.getenv("OPENAI_API_KEY")
#     if not api_key:
#         print("❌ OpenAI API Key not found in .env")
#         return

#     try:
#         client = OpenAI(api_key=api_key)
#         response = client.responses.create(
#             model="gpt-5.1-2025-11-13",
#             input=[{"role": "user", "content": "Say 'OpenAI is active!'"}]
#         )
#         print(f"✅ OpenAI Response: {response.choices[0].message.content.strip()}")
#     except Exception as e:
#         print(f"❌ OpenAI Error: {e}")
# Groq
def test_groq():
    api_key=os.getenv("GROQ_API_KEY")
    if not api_key:
        print("❌ Groq API Key not found in .env")
        return
    groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    groq_response = groq_client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": "Say hello from Groq in one sentence."}]
    )
    print("Groq:        ", groq_response.choices[0].message.content)

if __name__ == "__main__":
    print("--- Testing API Keys ---")
    test_gemini()
    # test_openai()
    test_groq()