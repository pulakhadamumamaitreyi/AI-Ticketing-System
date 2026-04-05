import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_ticket(user_input: str):
    prompt = f"""
You are an AI ticket analyzer.

Return STRICT JSON:

{{
  "category": "",
  "summary": "",
  "severity": "",
  "resolution_type": "",
  "sentiment": "",
  "department": "",
  "suggested_employee": "",
  "confidence": "",
  "estimated_time": ""
}}

Ticket:
{user_input}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    content = response.choices[0].message.content

    import json
    return json.loads(content)
