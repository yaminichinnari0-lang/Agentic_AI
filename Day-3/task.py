
"""
DAY 3 - AI TESTING, PROMPT IMPROVEMENT AND AGENTS
Business: Royale Blossom Restaurant
AI Assistant: BlossomBot

Install:
    pip install openai

Run:
    python task.py
"""

import os
import csv
from pathlib import Path
from openai import OpenAI

# ==========================================
# CONFIGURATION
# ==========================================

MODEL = "gpt-4o-mini"

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

TEST_FILE = Path(__file__).parent / "tests.csv"


# ==========================================
# TASK 1: YOUR BUSINESS
# ==========================================

BUSINESS = {
    "name": "Royale Blossom",
    "type": "Vegetarian Restaurant",
    "location": "India",
    "currency": "INR",
    "assistant": "BlossomBot",
    "description": "A restaurant serving starters, main course, desserts and beverages."
}

MENU = {
    "Starters": {
        "Veg Spring Rolls": 149,
        "Paneer Tikka": 199,
        "Crispy Corn": 169
    },

    "Main Course": {
        "Veg Biryani": 189,
        "Paneer Butter Masala": 229,
        "Mushroom Fried Rice": 179
    },

    "Desserts": {
        "Chocolate Brownie": 99,
        "Gulab Jamun": 79,
        "Eggless Chocolate Cake": 349
    },

    "Beverages": {
        "Fresh Lime Soda": 69,
        "Cold Coffee": 119,
        "Mango Milkshake": 129
    }
}


SYSTEM = f"""
You are {BUSINESS['assistant']}, the official AI assistant
of {BUSINESS['name']}.

BUSINESS DETAILS:
Name: {BUSINESS['name']}
Type: {BUSINESS['type']}
Location: {BUSINESS['location']}
Currency: {BUSINESS['currency']}

DESCRIPTION:
{BUSINESS['description']}

MENU:
{MENU}

YOUR RESPONSIBILITIES:
1. Answer customer questions.
2. Explain menu items and prices.
3. Recommend food items.
4. Help customers with restaurant queries.
5. Be polite and friendly.

RULES:
- Recommend only available menu items.
- Never invent prices.
- Always use Indian Rupees.
- Do not promise unconfirmed delivery timings.
- If information is unavailable, say so honestly.
"""


# ==========================================
# COMMON AI FUNCTION
# ==========================================

def ask_ai(system_prompt, question, temperature=0.2):
    """Send a customer question to BlossomBot."""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": question
            }
        ],
        temperature=temperature
    )

    return response.choices[0].message.content.strip()


# ==========================================
# TASK 2: YOUR TESTS
# Load 10 questions from tests.csv
# ==========================================

def load_tests():
    """Read customer questions and expected keywords from CSV."""

    tests = []

    with open(
        TEST_FILE,
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:
            tests.append(row)

    return tests


def run_tests(system_prompt, temperature=0.2, label="TEST"):
    """Run all customer tests and calculate pass rate."""

    print(f"\n========== {label} ==========")

    tests = load_tests()

    passed = 0
    failed = 0

    for i, test in enumerate(tests, start=1):

        question = test["question"]
        expected = test["must_include"]

        answer = ask_ai(
            system_prompt,
            question,
            temperature
        )

        if expected.lower() in answer.lower():

            print(f"\nTest {i}: PASS")
            passed += 1

        else:

            print(f"\nTest {i}: FAIL")
            failed += 1

        print("Question:", question)
        print("Expected:", expected)
        print("Answer:", answer)

    total = len(tests)

    pass_rate = (
        passed / total * 100
        if total > 0 else 0
    )

    print("\n---------- TEST SUMMARY ----------")
    print("Total Tests:", total)
    print("Passed:", passed)
    print("Failed:", failed)
    print(f"Pass Rate: {pass_rate:.2f}%")

    return pass_rate


# ==========================================
# TASK 3: IMPROVE THE PROMPT
# Compare original and improved pass rates
# ==========================================

IMPROVED_SYSTEM = SYSTEM + """

ADDITIONAL RESPONSE INSTRUCTIONS:

- Answer the exact customer question directly.
- Include exact menu item names.
- Include correct prices from the menu.
- For recommendations, mention the item name and price.
- Keep answers short, clear and useful.
"""


def improvement_task():

    print("\n========== TASK 3: IMPROVE ==========")

    print("\n1. Original Prompt")

    original_rate = run_tests(
        SYSTEM,
        temperature=0.2,
        label="ORIGINAL PROMPT"
    )

    print("\n2. Improved Prompt")

    improved_rate = run_tests(
        IMPROVED_SYSTEM,
        temperature=0.2,
        label="IMPROVED PROMPT"
    )

    difference = improved_rate - original_rate

    print("\n========== COMPARISON ==========")

    print(f"Original Pass Rate: {original_rate:.2f}%")
    print(f"Improved Pass Rate: {improved_rate:.2f}%")

    if difference > 0:
        print("Result: Pass rate went UP.")

    elif difference < 0:
        print("Result: Pass rate went DOWN.")

    else:
        print("Result: Pass rate remained the SAME.")

    print(f"Difference: {difference:+.2f} percentage points")


# ==========================================
# TASK 4: SWITCH TEMPERATURE TO 1.0
# Run tests twice and compare responses
# ==========================================

def switch_task():

    print("\n========== TASK 4: TEMPERATURE SWITCH ==========")

    tests = load_tests()

    print("Temperature: 1.0")

    # First run
    print("\n---------- RUN 1 ----------")

    answers1 = []

    for test in tests:

        answer = ask_ai(
            IMPROVED_SYSTEM,
            test["question"],
            temperature=1.0
        )

        answers1.append(answer)

        print("\nQuestion:", test["question"])
        print("Answer:", answer)

    # Second run
    print("\n---------- RUN 2 ----------")

    answers2 = []

    for test in tests:

        answer = ask_ai(
            IMPROVED_SYSTEM,
            test["question"],
            temperature=1.0
        )

        answers2.append(answer)

        print("\nQuestion:", test["question"])
        print("Answer:", answer)

    # Compare both runs
    changes = 0

    for i in range(len(tests)):

        if answers1[i] != answers2[i]:
            changes += 1

    same = len(tests) - changes

    print("\n========== RESULT ==========")

    print("Total Questions:", len(tests))
    print("Different Responses:", changes)
    print("Same Responses:", same)

    if changes > 0:
        print("Observation: Responses changed between runs.")

    else:
        print("Observation: All responses were identical.")

    print(
        "Higher temperature allows more variation, "
        "but different answers are not guaranteed."
    )


# ==========================================
# TASK 5: AGENT OR NOT?
# Identify three business jobs
# ==========================================

def agent_task():

    print("\n========== TASK 5: AGENT OR NOT? ==========")

    jobs = [

        {
            "job": "Calculate customer bill",
            "type": "PLAIN CODE",
            "reason": "Python can calculate the total using arithmetic."
        },

        {
            "job": "Answer customer menu questions",
            "type": "ONE LLM CALL",
            "reason": "One AI call can understand and answer the question."
        },

        {
            "job": "Handle complete customer orders",
            "type": "AGENT",
            "reason": "An agent can check availability, calculate bills and submit orders using tools."
        }

    ]

    for i, item in enumerate(jobs, start=1):

        print(f"\nJob {i}: {item['job']}")

        print("Type:", item["type"])

        print("Reason:", item["reason"])


# ==========================================
# MAIN FUNCTION
# ==========================================

def main():

    if not os.getenv("OPENAI_API_KEY"):

        print("ERROR: API KEY NOT FOUND!")

        print("Set your OPENAI_API_KEY before running.")

        return

    if not TEST_FILE.exists():

        print("ERROR: tests.csv file not found!")

        return

    print("\n🌸 WELCOME TO ROYALE BLOSSOM AI LAB 🌸")

    # Task 1
    print("\n========== TASK 1: YOUR BUSINESS ==========")

    print("Business:", BUSINESS["name"])
    print("Type:", BUSINESS["type"])
    print("AI Assistant:", BUSINESS["assistant"])

    # Task 2
    run_tests(
        SYSTEM,
        temperature=0.2,
        label="CUSTOMER TESTS"
    )

    # Task 3
    improvement_task()

    # Task 4
    switch_task()

    # Task 5
    agent_task()

    print("\n===================================")
    print("DAY 3 TASK COMPLETED SUCCESSFULLY!")
    print("THANK YOU FOR VISITING ROYALE BLOSSOM")
    print("===================================")


if __name__ == "__main__":
    main()
