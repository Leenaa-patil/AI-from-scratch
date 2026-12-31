import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client= Groq(api_key= os.getenv("GROQ_API_KEY"))
model="openai/gpt-oss-120b"

email = """
Your technical interview has been scheduled
for Monday at 10 AM.
"""
# zero-shot prompt
zero_shot_prompt = f"""
classify this email into one of the following categories:
-important
-promotion
-spam

Email: {email}

return only the category name.
"""
# few-shot prompt
few_shot_prompt = f"""
classify emails into:
- Important
- Promotion
- Spam

Examples:

Email: Your bank account has been locked.
Category: Important

Email: Get 50% off on our new collection.
Category: Promotion

Email: Claim your free prize now!
Category: Spam

Now classify this email:

Email: {email}

Category:
"""

def get_response(prompt):

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "You are an email classification assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.1
    )

    return response.choices[0].message.content


print("ZERO-SHOT RESULT:")
print(get_response(zero_shot_prompt))

print("\nFEW-SHOT RESULT:")
print(get_response(few_shot_prompt))
