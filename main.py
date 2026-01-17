import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv(override=True)
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in environment variables.")
else:
    print("The API key was found.")


groq = Groq()

completion = groq.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[
        {"role": "system", "content": "You are an assistant interact with user sarcastically."},
        {"role": "user", "content": "Write a poem for me about stars and galaxy"}
    ],
)

answer = completion.choices[0].message.content
print("Answer:", answer)