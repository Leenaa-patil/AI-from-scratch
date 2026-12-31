
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

model = "openai/gpt-oss-120b"

prompts = [
    {
        "role": "user",
        "content": "Explain Python decorators."
    },
    {
        "role": "system",
        "content": "You are a beginner-friendly Python teacher."
    }
]

for i, message in enumerate(prompts):

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": message["content"]
            }
            if message["role"] == "system"
            else {
                "role": "user",
                "content": message["content"]
            }
        ],
        temperature=0.3
    )

    print(f"\nExperiment {i + 1}:")
    print(response.choices[0].message.content)
