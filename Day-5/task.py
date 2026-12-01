
"""
DAY 5 - CHROMADB, KNOWLEDGE SEARCH & AGENT MEMORY

Business: Royale Blossom Restaurant
AI Assistant: BlossomBot

Install:
    pip install -U langchain langchain-openai langchain-chroma chromadb langgraph pydantic

Run:
    python task.py
"""

import os
from pathlib import Path

from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.tools import tool
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver


# ==================================================
# CONFIGURATION
# ==================================================

MODEL = "gpt-4o-mini"

DB_PATH = Path(__file__).parent / "chroma_db"

client = ChatOpenAI(
    model=MODEL,
    temperature=0.2,
    api_key=os.getenv("OPENAI_API_KEY")
)

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small",
    api_key=os.getenv("OPENAI_API_KEY")
)


# ==================================================
# TASK 1: YOUR KNOWLEDGE
# 18 business facts - one fact per chunk
# ==================================================

BUSINESS_FACTS = [

    "Royale Blossom is a vegetarian restaurant.",

    "The AI customer assistant of Royale Blossom is named BlossomBot.",

    "Royale Blossom serves starters, main course, desserts and beverages.",

    "Veg Spring Rolls are available for ₹149.",

    "Paneer Tikka is available for ₹199.",

    "Crispy Corn is available for ₹169.",

    "Veg Biryani is available for ₹189.",

    "Paneer Butter Masala is available for ₹229.",

    "Mushroom Fried Rice is available for ₹179.",

    "Chocolate Brownie is available for ₹99.",

    "Gulab Jamun is available for ₹79.",

    "Eggless Chocolate Cake is available for ₹349.",

    "Fresh Lime Soda is available for ₹69.",

    "Cold Coffee is available for ₹119.",

    "Mango Milkshake is available for ₹129.",

    "Customers can ask BlossomBot about menu items and their prices.",

    "BlossomBot can help customers calculate their food bills.",

    "Customers can request table bookings at Royale Blossom."
]


def create_knowledge_base():
    """Create a ChromaDB collection and store restaurant facts."""

    print("\n========== TASK 1: YOUR KNOWLEDGE ==========")

    vector_store = Chroma(
        collection_name="royale_blossom_knowledge",
        embedding_function=embeddings,
        persist_directory=str(DB_PATH)
    )

    # Store each fact as one separate document.
    existing = vector_store.get()

    if not existing["ids"]:

        documents = [
            Document(
                page_content=fact,
                metadata={
                    "business": "Royale Blossom",
                    "source": "Business Knowledge"
                }
            )
            for fact in BUSINESS_FACTS
        ]

        ids = [
            f"royale_fact_{i}"
            for i in range(len(documents))
        ]

        vector_store.add_documents(
            documents=documents,
            ids=ids
        )

        print("Knowledge stored successfully!")

    else:

        print("Existing ChromaDB knowledge loaded.")

    print("Total business facts:", len(BUSINESS_FACTS))

    print("Database location:", DB_PATH)

    return vector_store


# ==================================================
# TASK 2: YOUR SEARCH TOOL
# Search the business knowledge using ChromaDB
# ==================================================

vector_store = None


@tool
def search_restaurant_knowledge(query: str) -> str:
    """
    Search the Royale Blossom restaurant knowledge database.

    Topics covered:
    - Restaurant introduction and business details.
    - Restaurant food categories.
    - Starters and their prices.
    - Main course items and their prices.
    - Desserts and their prices.
    - Beverages and their prices.
    - BlossomBot customer assistance.
    - Menu questions and bill calculations.
    - Basic table booking information.

    Use this tool when a customer asks a question
    about Royale Blossom business information.
    """

    if vector_store is None:
        return "Knowledge database is not initialized."

    results = vector_store.similarity_search(
        query,
        k=3
    )

    if not results:
        return "No relevant information found in the knowledge database."

    return "\n".join(
        document.page_content
        for document in results
    )


def search_tool_task():

    print("\n========== TASK 2: SEARCH TOOL ==========")

    questions = [
        "What desserts are available?",
        "What is the price of Veg Biryani?",
        "Tell me about Royale Blossom."
    ]

    for question in questions:

        print("\nCustomer:", question)

        result = search_restaurant_knowledge.invoke({
            "query": question
        })

        print("Search Result:")
        print(result)


# ==================================================
# DAY 4 TOOLS
# Keep the earlier business tools
# ==================================================

MENU = {
    "Veg Spring Rolls": 149,
    "Paneer Tikka": 199,
    "Crispy Corn": 169,
    "Veg Biryani": 189,
    "Paneer Butter Masala": 229,
    "Mushroom Fried Rice": 179,
    "Chocolate Brownie": 99,
    "Gulab Jamun": 79,
    "Eggless Chocolate Cake": 349,
    "Fresh Lime Soda": 69,
    "Cold Coffee": 119,
    "Mango Milkshake": 129
}


@tool
def check_menu(item: str) -> str:
    """Check whether a food item is available and return its price."""

    for menu_item, price in MENU.items():

        if menu_item.lower() == item.lower():

            return f"{menu_item} is available for ₹{price}."

    return f"{item} is not available in the menu."


@tool
def calculate_bill(item: str, quantity: int) -> str:
    """Calculate the total bill for a menu item and quantity."""

    if quantity <= 0:
        return "Quantity must be greater than zero."

    if item not in MENU:
        return f"{item} is not available."

    total = MENU[item] * quantity

    return (
        f"Item: {item}\n"
        f"Quantity: {quantity}\n"
        f"Total Bill: ₹{total}"
    )


# ==================================================
# TASK 3: YOUR AGENT
# Add ChromaDB search tool and checkpointer
# ==================================================

SYSTEM = """
You are BlossomBot, the official AI assistant
of Royale Blossom Restaurant.

You have access to these tools:

1. check_menu
2. calculate_bill
3. search_restaurant_knowledge

IMPORTANT RULES:

- Use the knowledge search tool for restaurant information.
- Answer using only information supported by retrieved facts.
- Never invent menu items, prices, offers, timings or policies.
- If the retrieved information does not answer the question,
  clearly say:
  "I don't have that information in my restaurant knowledge.
   I will check with the restaurant team."
- Do not guess missing details.
- Use the menu calculation tool for bill calculations.
- Be friendly, polite and helpful.
"""


checkpointer = InMemorySaver()

agent = create_agent(
    model=client,
    tools=[
        check_menu,
        calculate_bill,
        search_restaurant_knowledge
    ],
    system_prompt=SYSTEM,
    checkpointer=checkpointer
)


def ask_agent(question, thread_id):
    """Send a question to BlossomBot using a conversation thread."""

    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": question
                }
            ]
        },
        config={
            "configurable": {
                "thread_id": thread_id
            }
        }
    )

    return result["messages"][-1].content


def agent_task():

    print("\n========== TASK 3: YOUR AGENT ==========")

    # Thread 1
    print("\nTHREAD 1")

    answer1 = ask_agent(
        "What is the price of Veg Biryani?",
        "customer_001"
    )

    print("Assistant:", answer1)

    # Continue the same thread
    answer2 = ask_agent(
        "What about Paneer Tikka?",
        "customer_001"
    )

    print("Assistant:", answer2)

    # Thread 2
    print("\nTHREAD 2")

    answer3 = ask_agent(
        "What desserts are available?",
        "customer_002"
    )

    print("Assistant:", answer3)

    print("\nObservation:")

    print(
        "The same thread_id maintains its conversation history."
    )

    print(
        "A different thread_id creates a separate conversation."
    )


# ==================================================
# TASK 4: BREAK IT
# Ask something not present in business knowledge
# ==================================================

def break_task():

    print("\n========== TASK 4: BREAK IT ==========")

    question = (
        "Does Royale Blossom provide free airport pickup "
        "and what is the pickup timing?"
    )

    print("Customer:", question)

    answer = ask_agent(
        question,
        "unknown_question_001"
    )

    print("\nBlossomBot:", answer)

    print("\nObservation:")

    print(
        "Check whether the assistant admits that "
        "the information is unavailable."
    )

    print(
        "The improved SYSTEM rules instruct it not to "
        "invent information and to offer to check with the team."
    )


# ==================================================
# TASK 5: SIGN-OFF
# Run five knowledge-based tests and calculate pass rate
# ==================================================

TESTS = [

    {
        "question": "What is the price of Veg Biryani?",
        "must_include": "189"
    },

    {
        "question": "How much is Paneer Tikka?",
        "must_include": "199"
    },

    {
        "question": "What is the price of Chocolate Brownie?",
        "must_include": "99"
    },

    {
        "question": "How much is Cold Coffee?",
        "must_include": "119"
    },

    {
        "question": "What is the price of Eggless Chocolate Cake?",
        "must_include": "349"
    }

]


def signoff_task():

    print("\n========== TASK 5: SIGN-OFF ==========")

    passed = 0
    failed = 0

    for i, test in enumerate(TESTS, start=1):

        answer = ask_agent(
            test["question"],
            f"test_thread_{i}"
        )

        expected = test["must_include"]

        success = expected in answer

        if success:

            passed += 1
            status = "PASS"

        else:

            failed += 1
            status = "FAIL"

        print(f"\nTest {i}: {status}")

        print("Question:", test["question"])

        print("Expected:", expected)

        print("Answer:", answer)

    total = len(TESTS)

    pass_rate = (passed / total) * 100

    print("\n========== FINAL TEST REPORT ==========")

    print("Total Tests:", total)

    print("Passed:", passed)

    print("Failed:", failed)

    print(f"Pass Rate: {pass_rate:.2f}%")

    if pass_rate >= 80:

        print("SIGN-OFF: PASSED!")

    else:

        print("SIGN-OFF: NEEDS IMPROVEMENT.")

    print("Target Pass Rate: 80%")


# ==================================================
# MAIN FUNCTION
# ==================================================

def main():

    global vector_store

    if not os.getenv("OPENAI_API_KEY"):

        print("ERROR: OPENAI_API_KEY NOT FOUND!")

        return

    print("\n🌸 WELCOME TO DAY 5 - BLOSSOMBOT 🌸")

    # Task 1
    vector_store = create_knowledge_base()

    # Task 2
    search_tool_task()

    # Task 3
    agent_task()

    # Task 4
    break_task()

    # Task 5
    signoff_task()

    print("\n===================================")

    print("DAY 5 TASK COMPLETED!")

    print("ROYALE BLOSSOM - BLOSSOMBOT")

    print("===================================")


if __name__ == "__main__":
    main()
