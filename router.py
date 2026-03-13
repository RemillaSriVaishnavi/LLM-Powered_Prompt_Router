import os
from groq import Groq
from dotenv import load_dotenv
from prompts import SYSTEM_PROMPTS

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("MODEL_NAME")


def route_and_respond(message: str, intent_data: dict):

    intent = intent_data["intent"]

    if intent == "unclear":
        return """Could you clarify your request?

Are you asking for help with:
- coding
- data analysis
- writing improvement
- career advice
"""

    system_prompt = SYSTEM_PROMPTS.get(intent)

    full_prompt = f"""
{system_prompt}

User message:
{message}
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "user", "content": full_prompt}
        ]
    )

    return response.choices[0].message.content