import os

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


history = []

query = input("Please enter your query: ")
history.append(("user query", query))

# Step 1: routing. Classify the query and clean the label once
raw_label = call_llm(
    "You are a helpful support bot. Analyze the customer's query and reply "
    "with ONE of these labels only: 'refund', 'technical issue', 'others'.\n\n"
    f"query: {query}"
)
label = raw_label.lower().strip().strip(".'\"")
history.append(("query analysis", label))
print("Label:", label)

# Step 2: send it to the right specialist (exactly one branch runs)
if label == "refund":
    answer = call_llm(
        "You are a refund specialist. Provide a polite response to the "
        f"customer regarding their refund issue.\n\nissue: {query}"
    )
    history.append(("refund response", answer))
elif label == "technical issue":
    answer = call_llm(
        "You are a technical expert. Provide a polite response to the "
        f"customer regarding their technical issue.\n\nissue: {query}"
    )
    history.append(("technical response", answer))
else:
    # covers "others" and any unexpected label
    answer = call_llm(
        "You are a general support provider. Provide a polite response to "
        f"the customer regarding their issue.\n\nissue: {query}"
    )
    history.append(("general response", answer))

# Step 3: show the answer
print("Answer:", answer)