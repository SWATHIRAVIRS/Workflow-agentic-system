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


customer = (
    "Order id: 000222938. The order was delayed, and the customer has "
    "asked for a refund. Refund reference: RF-48213. "
    "The money will reach the customer's account in 3 to 5 working days."
)

CRITERIA = """1. A clear apology appears in the first two sentences.
2. It mentions the refund reference AND when the money will arrive.
3. The tone is polite: no blaming the customer, no cold phrases,
   and it ends with an offer of further help."""

MAX_ROUNDS = 3

# Generator: first draft
draft = call_llm(
    "Write a professional, polite email to a customer about their refund "
    "request. Use the exact details given and do not invent any. "
    "Reply with only the email text.\n\n"
    f"Details: {customer}"
)
print("Initial draft:\n", draft)

passed = False

for round_number in range(1, MAX_ROUNDS + 1):
    # Evaluator: check the draft against the criteria
    verdict = call_llm(
        "You are an evaluator. Check the email against these criteria:\n"
        f"{CRITERIA}\n\n"
        "Reply in exactly one of these forms:\n"
        "PASS\n"
        "FAIL: <what is wrong, in one or two sentences>\n\n"
        f"Email:\n{draft}"
    )
    print(f"\n--- Round {round_number} ---")
    print("Verdict:", verdict)

    if verdict.strip().upper().startswith("PASS"):
        passed = True
        break

    # Optimizer: rewrite using the feedback
    draft = call_llm(
        "Rewrite the email to fix the problems in the feedback. "
        "Keep the same details and do not invent any. "
        "Reply with only the email text.\n\n"
        f"Feedback: {verdict}\n\n"
        f"Email:\n{draft}"
    )

print("\n===== RESULT =====")
if passed:
    print(f"Passed in round {round_number}.")
else:
    print(f"Stopped after {MAX_ROUNDS} rounds without a pass.")
print("\nFinal draft:\n", draft)
