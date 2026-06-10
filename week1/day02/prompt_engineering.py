import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def call_llm(messages):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=messages
    )
    return response.choices[0].message.content

# Task: Classify customer sentiment
CUSTOMER_MESSAGE = "I have been waiting 3 weeks for my order and nobody is responding to my emails."

# 1. ZERO-SHOT PROMPT

zero_shot = [
    {"role": "system", "content": "You are a customer support analyst"},
     {"role": "user", "content": f"Classify the sentiment of this message as Positive, Neutral, or Negative. \n\nMessage:{CUSTOMER_MESSAGE}"} 
     ]

# 2. FEW-SHOT PROMPT
few_shot = [
    {"role": "system", "content": "You are a customer support analyst"},
    {"role": "user", "content": """Classify the sentiment of this message as Positive, Neutral, or Negative.
     
     Examples:
     Message: "Wow, I love this product!" -> Positive
     Message: "It arrived on time." -> Neutral
     Message: "This is the worst experience I've ever had." -> Negative

     Now classify this:
     Message: "I have been waiting 3 weeks for my order and nobody is responding to my emails."
     """}
]