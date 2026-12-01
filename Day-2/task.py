
"""
DAY 2 - PROMPT ENGINEERING & AI BUSINESS ASSISTANT
Business: Royale Blossom Restaurant
Project: BlossomBot

Install:
    pip install openai

Run:
    python task.py
"""

import os
import json
from openai import OpenAI

MODEL = "gpt-4o-mini"

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


# ==================================================
# TASK 1: PROMPT PARTS
# Remove RULES and ask the question.
# Restore RULES and ask again.
# ==================================================

BASE_PROMPT = """
You are a friendly customer support assistant
for Royale Blossom Restaurant.

Help customers with their questions.
Be polite and clear.
"""

RULES = """
RULES:
- Never promise delivery without confirmation.
- Do not invent delivery timings.
- If the timing is unknown, tell the customer
  that you will check with the delivery team.
"""


def ask_ai(system_prompt, user_message):
    """Send a prompt to the AI and return its response."""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_message
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content.strip()


def prompt_parts_task():

    print("\n========== TASK 1: PROMPT PARTS ==========")

    question = "Can you deliver in 1 hour?"

    # Without RULES
    print("\n1. RULES REMOVED")

    answer1 = ask_ai(
        BASE_PROMPT,
        question
    )

    print("Customer:", question)
    print("Assistant:", answer1)

    # With RULES
    print("\n2. RULES RESTORED")

    answer2 = ask_ai(
        BASE_PROMPT + RULES,
        question
    )

    print("Customer:", question)
    print("Assistant:", answer2)

    print("\nObservation:")
    print("Without rules, the assistant has less guidance.")
    print("With rules, it avoids making unconfirmed promises.")


# ==================================================
# TASK 2: FEW-SHOT LEARNING
# Three examples and five new messages.
# ==================================================

def classify_message(message):
    """Classify restaurant customer messages."""

    system_prompt = """
You are a customer message classifier
for Royale Blossom Restaurant.

Classify messages into these categories:

ORDER
BOOKING
COMPLAINT
MENU_QUERY

Learn from these examples:

Message: I want two veg biryanis.
Category: ORDER

Message: Can I reserve a table for four?
Category: BOOKING

Message: My food arrived cold.
Category: COMPLAINT

Return only the category name.
Do not explain.
"""

    result = ask_ai(
        system_prompt,
        message
    ).upper().strip()

    allowed = {
        "ORDER",
        "BOOKING",
        "COMPLAINT",
        "MENU_QUERY"
    }

    if result in allowed:
        return result

    return "UNCERTAIN"


def few_shot_task():

    print("\n========== TASK 2: FEW-SHOT LEARNING ==========")

    test_messages = [
        "Please send one paneer butter masala.",
        "Do you have a menu with prices?",
        "The delivery person has not arrived yet.",
        "Book a table for two this Sunday.",
        "I need three masala dosas."
    ]

    for i, message in enumerate(test_messages, start=1):

        category = classify_message(message)

        print(f"\nMessage {i}: {message}")
        print("Predicted Category:", category)


# ==================================================
# TASK 3: JSON OUTPUT
# Extract order details and parse using json.loads().
# ==================================================

def extract_order(message):
    """Extract customer order information as JSON."""

    system_prompt = """
Extract order details from the customer message.

Return valid JSON with exactly these keys:

name
item
qty
date
eggless

Instructions:
- Use null for missing information.
- Quantity must be a number when known.
- Eggless must be true or false when known.
- Return JSON only.
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": message
            }
        ],
        response_format={
            "type": "json_object"
        },
        temperature=0
    )

    return response.choices[0].message.content


def json_task():

    print("\n========== TASK 3: JSON OUTPUT ==========")

    customer_message = (
        "Hi, I am Ananya. I want 2 eggless "
        "chocolate cakes for 2026-12-05."
    )

    print("Customer Message:", customer_message)

    raw_json = extract_order(customer_message)

    try:

        order = json.loads(raw_json)

        print("\nParsed JSON:")
        print(json.dumps(order, indent=4))

        print("\nOrder Name:", order.get("name"))
        print("Order Item:", order.get("item"))
        print("Quantity:", order.get("qty"))
        print("Date:", order.get("date"))
        print("Eggless:", order.get("eggless"))

    except json.JSONDecodeError as error:

        print("Invalid JSON response!")
        print("Error:", error)
        print("Raw response:", raw_json)


# ==================================================
# TASK 4: MEMORY
# Set MAX_TURNS = 2.
# Tell name, chat for three turns, ask name again.
# ==================================================

MAX_TURNS = 2


def memory_chat(history, user_message):
    """Chat while keeping only the latest MAX_TURNS pairs."""

    messages = [
        {
            "role": "system",
            "content": (
                "You are a friendly assistant. "
                "Answer using only the conversation history "
                "provided to you."
            )
        }
    ]

    messages.extend(history)

    messages.append({
        "role": "user",
        "content": user_message
    })

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.2
    )

    answer = response.choices[0].message.content.strip()

    updated_history = history + [
        {
            "role": "user",
            "content": user_message
        },
        {
            "role": "assistant",
            "content": answer
        }
    ]

    # Keep only the latest two conversation turns.
    updated_history = updated_history[-(MAX_TURNS * 2):]

    return answer, updated_history


def memory_task():

    print("\n========== TASK 4: MEMORY ==========")

    print("MAX_TURNS =", MAX_TURNS)

    history = []

    conversations = [

        "My name is Ananya. Please remember my name.",

        "I love chocolate cake.",

        "What is your favourite dessert?",

        "I am planning a family dinner this weekend.",

        "Now, what is my name?"
    ]

    for i, message in enumerate(conversations, start=1):

        answer, history = memory_chat(
            history,
            message
        )

        print(f"\nTurn {i}")
        print("User:", message)
        print("Assistant:", answer)

    print("\nExplanation:")

    print(
        "MAX_TURNS is 2, so only the latest two "
        "user-assistant conversation pairs are retained."
    )

    print(
        "The original message containing the name "
        "is removed after more conversations."
    )

    print(
        "Therefore, the assistant may not remember "
        "the name when asked again."
    )

    print(
        "This is limited conversation history, "
        "not permanent memory."
    )


# ==================================================
# TASK 5: MY BUSINESS
# ROYALE BLOSSOM RESTAURANT
# ==================================================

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


BUSINESS_SYSTEM_PROMPT = """
You are BlossomBot, the official AI assistant
of Royale Blossom Restaurant.

Your responsibilities:

1. Help customers explore the restaurant menu.
2. Explain item prices.
3. Recommend suitable food items.
4. Answer politely and clearly.
5. Use only the provided menu.
6. Never invent prices or menu items.
7. Do not promise delivery times without confirmation.
8. Mention all prices in Indian Rupees (₹).

Be friendly, professional and helpful.
"""


def show_menu():
    """Display all menu categories and their prices."""

    print("\n🌸 ROYALE BLOSSOM MENU 🌸")

    for category, items in MENU.items():

        print(f"\n{category}")

        for item, price in items.items():

            print(f"{item} : ₹{price}")


def business_task():

    print("\n========== TASK 5: MY BUSINESS ==========")

    show_menu()

    question = (
        "Suggest a vegetarian main-course item "
        "and tell me its price."
    )

    menu_context = (
        "Here is the official restaurant menu:\n"
        + json.dumps(MENU, indent=2)
    )

    answer = ask_ai(
        BUSINESS_SYSTEM_PROMPT + "\n" + menu_context,
        question
    )

    print("\nCustomer:", question)

    print("\nBlossomBot:", answer)


# ==================================================
# MAIN FUNCTION
# ==================================================

def main():

    if not os.getenv("OPENAI_API_KEY"):

        print("ERROR: API key not found!")

        print(
            "Please set your OPENAI_API_KEY "
            "environment variable."
        )

        return

    print("\n🌸 WELCOME TO ROYALE BLOSSOM AI LAB 🌸")

    prompt_parts_task()

    few_shot_task()

    json_task()

    memory_task()

    business_task()

    print("\n===================================")

    print("DAY 2 TASK COMPLETED SUCCESSFULLY!")

    print("Thank you for visiting Royale Blossom!")

    print("===================================")


if __name__ == "__main__":
    main()
