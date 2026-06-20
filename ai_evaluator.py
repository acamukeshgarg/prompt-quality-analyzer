import os
from dotenv import load_dotenv

load_dotenv()

print("API KEY =", os.getenv("OPENAI_API_KEY"))

from openai import OpenAI
import os

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def evaluate_prompt(prompt):

    evaluation_prompt = f"""
You are a Prompt Quality Auditor.

Score the prompt:

Clarity (0-20)
Context (0-20)
Specificity (0-20)
Structure (0-15)
Constraints (0-15)
Goal Alignment (0-10)

Return JSON only.

Prompt:
{prompt}
"""

    response = client.chat.completions.create(
        model="gpt-5",
        messages=[
            {"role": "user", "content": evaluation_prompt}
        ]
    )

    return response.choices[0].message.content