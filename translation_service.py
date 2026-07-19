import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def translate_text(text, target_lang):
    try:
        if not text:
            return "Empty text"

        prompt = f"""
You are a professional translator.

Translate the following English news text into {target_lang}.

Rules:
- Return ONLY the translated text-
- Do NOT repeat the original text
- Do NOT add explanations
- Keep meaning accurate and natural
- Keep names unchanged

Text:
{text}
"""

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0,
            max_tokens=800
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        return f"Translation error: {str(e)}"