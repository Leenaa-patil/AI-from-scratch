import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
response= client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "system",
            "content":  "You are a beginner-friendly Python tutor."
        },
        {
            "role": "user",
            "content": "Explain Python functions with a simple example."
        }
    ],

    temperature=0.3,
)

print(response.choices[0].message.content)