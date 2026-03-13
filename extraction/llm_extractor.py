import json
import os
import re
from groq import Groq
from dotenv import load_dotenv
from extraction.prompt import EXTRACTION_PROMPT

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def extract_country_data(content):

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": EXTRACTION_PROMPT},
            {"role": "user", "content": content[:12000]}
        ]
    )

    text = response.choices[0].message.content

    # extract JSON from response
    match = re.search(r"\{.*\}", text, re.DOTALL)

    if match:
        json_text = match.group(0)
        return json.loads(json_text)

    else:
        print("LLM returned invalid JSON:")
        print(text)
        return None