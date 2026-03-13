import os
import json
import re
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("MODEL_NAME")


def classify_intent(message: str):

    prompt = f"""
Classify the user's request into ONE of these categories:

code
data
writing
career
unclear

Respond ONLY with JSON like this:

{{"intent":"code","confidence":0.95}}

User message:
{message}
"""

    try:

        response = client.chat.completions.create(
            model=MODEL,
            temperature=0,
            messages=[
                {"role": "system", "content": "You are a classifier that returns only JSON."},
                {"role": "user", "content": prompt}
            ]
        )

        output = response.choices[0].message.content.strip()


        # Extract JSON safely
        match = re.search(r"\{.*?\}", output, re.DOTALL)

        if match:
            json_text = match.group()
            result = json.loads(json_text)
            return result

        return {"intent": "unclear", "confidence": 0.0}

    except Exception as e:
        print("Classifier error:", e)
        return {"intent": "unclear", "confidence": 0.0}