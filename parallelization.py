import os
import time
from concurrent.futures import ThreadPoolExecutor

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("CLAUDE_API_KEY"),
    base_url="https://api.ai.kodekloud.com/v1",
)


def call_llm(prompt):
    result = client.chat.completions.create(
        model="claude-haiku-5-5",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
    )
    return result.choices[0].message.content


# A sample document with one spelling mistake and one false claim
document = (
    "The Supreme Court of India is located in Mumbai. "
    "The petitioner recieved the notice on 5 March 2024."
)

# Three independent checks. Each one only READS the document
prompts = [
    f"List any spelling or grammar mistakes in this text. Be brief.\n\n{document}",
    f"List any claims in this text that look factually false. Be brief.\n\n{document}",
    f"Is the tone of this text professional and polite? Answer in one sentence.\n\n{document}",
]
headings = ["Spelling and grammar", "False claims", "Tone"]

# One after another
start = time.time()
sequential_results = [call_llm(p) for p in prompts]
sequential_time = time.time() - start

# All three at the same time
start = time.time()
with ThreadPoolExecutor() as pool:
    parallel_results = list(pool.map(call_llm, prompts))
parallel_time = time.time() - start

# Combined report
print("===== REPORT =====")
for heading, result in zip(headings, parallel_results):
    print(f"\n## {heading}\n{result}")

print("\n===== TIMING =====")
print(f"One after another: {sequential_time:.1f} seconds")
print(f"In parallel:       {parallel_time:.1f} seconds")
