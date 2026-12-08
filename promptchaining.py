import os

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

client = OpenAI(
    api_key = os.getenv("CLAUDE_API_KEY"),
    base_url = "https://api.ai.kodekloud.com/v1",
)

def call_llm(prompt):
    response = client.chat.completions.create(
        model = "claude-haiku-5-5",
        messages = [{"role": "user", "content": prompt}],
        temperature = 0.2,
    )
    return response.choices[0].message.content

product = "a steel water bottle that keeps drinks cold for 24 hours"

description = call_llm(f"write a product description for {product} in 2 lines")
print("Description:",description)

translate = call_llm(f"translate the following text to tamil: {description}")
print("Translation:",translate)