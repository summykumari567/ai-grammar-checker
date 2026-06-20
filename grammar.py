from openai import OpenAI
from src.prompts import GRAMMAR_PROMPT

client = OpenAI(api_key="YOUR_OPENAI_API_KEY")

def correct_grammar(text):
    prompt = GRAMMAR_PROMPT.format(text=text)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content