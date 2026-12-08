import os
from dotenv import load_dotenv
from openai import APIError, OpenAI

load_dotenv()

client = OpenAI(
    base_url=os.getenv("LLM_BASE_URL"),
    api_key=os.getenv("LLM_API_KEY"),
)

model = os.getenv("LLM_MODEL", "gemini-4-hydrogen").strip()

try:
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": "Привет! Подтверди одним предложением, что API работает."}
        ],
    )
    print(response.choices[0].message.content)
except APIError as e:
    print("Status:", e.status_code)
    print("Message:", e.message)
    print("Body:", e.body)