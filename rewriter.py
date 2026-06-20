def rewrite_prompt(prompt):

    p = prompt.lower()

    role = "Subject Matter Expert"

    if "tax" in p or "704" in p:
        role = "US Partnership Tax Partner"

    elif "finance" in p:
        role = "Financial Analyst"

    elif "legal" in p:
        role = "Senior Legal Counsel"

    improved_prompt = f"""
Act as a {role}.

Context:
I want a detailed and high-quality response.

Task:
{prompt}

Requirements:
- Explain step by step
- Include practical examples
- Mention common mistakes
- Use bullet points where helpful

Output Format:
1. Overview
2. Detailed Explanation
3. Examples
4. Key Takeaways

Keep the response concise but comprehensive.
"""

    return improved_prompt.strip()