import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def explain_with_ai(error_output):
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a senior Python developer."},
                {"role": "user", "content": f"Explain this pytest error and suggest fix:\n{error_output}"}
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"AI Error: {e}"