import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client= Groq( api_key=os.getenv("GROQ_API_KEY"))

temperatures=[0.1, 0.7, 1.3]

for tempp in temperatures:
  response= client.chat.completions.create(
  model="openai/gpt-oss-120b",
  messages=[
            {
                "role": "user",
                "content": "Give me a creative name for an AI assistant."
            }
        ],
  temperature=tempp,
  )
  print(f"\nTemperature: {tempp}")
  print(response.choices[0].message.content)  
