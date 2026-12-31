
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

model = "openai/gpt-oss-120b"

question = """
A shop sells notebooks for Rs. 50 each.

I buy 3 notebooks and pay Rs. 200.

How much change should I receive?
"""

prompts = [
    {
        "name": "Direct Prompt",
        "content": f"""
        Answer this question:

        {question}

        Give only the final answer.
        """
    },
    {
        "name": "Structured Explanation Prompt",
        "content": f"""
        Solve this problem.

        Show:
        1. The total cost.
        2. The subtraction required.
        3. The final answer.

        Question:
        {question}
        """
    }
]

for prompt in prompts:

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": prompt["content"]
            }
        ],
        temperature=0.2
    )

    print("\n" + "=" * 40)
    print(prompt["name"])
    print("=" * 40)

    print(response.choices[0].message.content)
