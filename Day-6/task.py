
"""
DAY 6 - LANGGRAPH, STATE, ROUTER & CONDITIONAL EDGES

Business: Royale Blossom Restaurant
AI Assistant: BlossomBot

Install:
    pip install -U langchain langchain-openai langgraph pydantic

Run:
    python task.py

For graph visualization in Google Colab:
    from IPython.display import Image, display
    display(Image(app.get_graph().draw_mermaid_png()))
"""

import os
from typing import TypedDict, Literal

from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END


# ==================================================
# CONFIGURATION
# ==================================================

MODEL = "gpt-4o-mini"

client = ChatOpenAI(
    model=MODEL,
    temperature=0.2,
    api_key=os.getenv("OPENAI_API_KEY")
)


# ==================================================
# TASK 1: DRAW FIRST
# Workflow:
# START -> CLASSIFY -> DECISION -> HANDLER -> END
# ==================================================

WORKFLOW = """
START
  |
  v
CLASSIFY CUSTOMER MESSAGE
  |
  v
DECISION: WHAT DOES THE CUSTOMER NEED?
  |
  |------ MENU ------> MENU HANDLER ------|
  |                                      |
  |------ BOOKING ---> BOOKING HANDLER --|----> END
  |                                      |
  |------ COMPLAINT -> COMPLAINT HANDLER |
  |                                      |
  |------ OTHER -----> GENERAL HANDLER --|
"""


def show_workflow():

    print("\n========== TASK 1: WORKFLOW ==========")

    print(WORKFLOW)

    print("Decision Point: Customer Intent")

    print("MENU -> Menu Handler")
    print("BOOKING -> Booking Handler")
    print("COMPLAINT -> Complaint Handler")
    print("OTHER -> General Handler")


# ==================================================
# TASK 2: YOUR STATE
# Define workflow state using TypedDict
# ==================================================

class RestaurantState(TypedDict, total=False):

    customer_message: str

    intent: str

    response: str

    route_history: list[str]


# ==================================================
# TASK 3: YOUR ROUTER
# Use Literal intents for classification
# ==================================================

class IntentResult(BaseModel):

    intent: Literal[
        "menu",
        "booking",
        "complaint",
        "other"
    ] = Field(
        description="The customer's main intent"
    )


classifier = client.with_structured_output(
    IntentResult
)


def classify_node(state: RestaurantState):
    """Identify the customer's intent using an LLM classifier."""

    print("\n[CLASSIFIER NODE]")

    message = state["customer_message"]

    result = classifier.invoke(
        f"""
        Classify the following customer message
        for Royale Blossom Restaurant.

        Choose exactly one intent:

        menu:
        Questions about food, menu items and prices.

        booking:
        Questions about reserving or booking tables.

        complaint:
        Complaints about food, delivery or service.

        other:
        Any other question.

        Customer message: {message}
        """
    )

    intent = result.intent

    print("Detected Intent:", intent)

    return {
        "intent": intent,
        "route_history": ["classify"]
    }


# ==================================================
# MENU NODE
# ==================================================

MENU = {
    "Veg Biryani": 189,
    "Paneer Tikka": 199,
    "Paneer Butter Masala": 229,
    "Chocolate Brownie": 99,
    "Gulab Jamun": 79,
    "Cold Coffee": 119,
    "Eggless Chocolate Cake": 349
}


def menu_node(state: RestaurantState):
    """Handle customer questions about restaurant menu and prices."""

    message = state["customer_message"]

    response = client.invoke(
        f"""
        You are BlossomBot of Royale Blossom Restaurant.

        Official menu:
        {MENU}

        Answer this customer menu question.
        Use only the provided menu and prices.
        Do not invent items or prices.

        Customer: {message}
        """
    )

    print("\n[MENU HANDLER]")

    return {
        "response": response.content,
        "route_history": state.get("route_history", []) + ["menu"]
    }


# ==================================================
# BOOKING NODE
# ==================================================

def booking_node(state: RestaurantState):
    """Handle customer table reservation questions."""

    message = state["customer_message"]

    response = client.invoke(
        f"""
        You are BlossomBot of Royale Blossom Restaurant.

        Help the customer with table booking.

        Ask for missing information such as:
        customer name, number of guests, date and time.

        Do not claim a booking is confirmed.
        No actual reservation system is connected.

        Customer: {message}
        """
    )

    print("\n[BOOKING HANDLER]")

    return {
        "response": response.content,
        "route_history": state.get("route_history", []) + ["booking"]
    }


# ==================================================
# COMPLAINT NODE
# ==================================================

def complaint_node(state: RestaurantState):
    """Handle customer complaints politely."""

    message = state["customer_message"]

    response = client.invoke(
        f"""
        You are BlossomBot of Royale Blossom Restaurant.

        Respond politely to the customer's complaint.
        Apologize for the inconvenience.
        Ask for relevant order details if required.
        Do not invent refunds or claim that an issue is resolved.

        Customer: {message}
        """
    )

    print("\n[COMPLAINT HANDLER]")

    return {
        "response": response.content,
        "route_history": state.get("route_history", []) + ["complaint"]
    }


# ==================================================
# GENERAL NODE
# ==================================================

def general_node(state: RestaurantState):
    """Handle general questions that do not match other categories."""

    message = state["customer_message"]

    response = client.invoke(
        f"""
        You are BlossomBot of Royale Blossom Restaurant.

        Answer this general customer question politely.
        If it is outside restaurant information,
        say that the restaurant team can help confirm it.

        Customer: {message}
        """
    )

    print("\n[GENERAL HANDLER]")

    return {
        "response": response.content,
        "route_history": state.get("route_history", []) + ["general"]
    }


# ==================================================
# CONDITIONAL ROUTER
# Decide which node should execute next
# ==================================================

def route_customer(
    state: RestaurantState
) -> Literal[
    "menu",
    "booking",
    "complaint",
    "other"
]:
    """Route the customer to the correct handler."""

    return state["intent"]


# ==================================================
# BUILD LANGGRAPH
# Minimum three nodes and one conditional edge
# ==================================================

def build_graph():

    graph = StateGraph(RestaurantState)

    # Add nodes
    graph.add_node("classify", classify_node)

    graph.add_node("menu", menu_node)

    graph.add_node("booking", booking_node)

    graph.add_node("complaint", complaint_node)

    graph.add_node("general", general_node)

    # Start with classifier
    graph.add_edge(START, "classify")

    # Conditional routing
    graph.add_conditional_edges(
        "classify",
        route_customer,
        {
            "menu": "menu",
            "booking": "booking",
            "complaint": "complaint",
            "other": "general"
        }
    )

    # Every handler ends the workflow
    graph.add_edge("menu", END)

    graph.add_edge("booking", END)

    graph.add_edge("complaint", END)

    graph.add_edge("general", END)

    return graph.compile()


# ==================================================
# TASK 4: SEE IT
# Visualize the graph
# ==================================================

def visualize_graph(app):

    print("\n========== TASK 4: GRAPH VISUALIZATION ==========")

    mermaid = app.get_graph().draw_mermaid()

    print("\nGraph Structure:")
    print(mermaid)

    print("\nGraph contains:")
    print("1. Classifier Node")
    print("2. Menu Node")
    print("3. Booking Node")
    print("4. Complaint Node")
    print("5. General Node")

    print("\nDecision: Conditional routing based on intent.")

    # Optional PNG visualization
    try:

        png_data = app.get_graph().draw_mermaid_png()

        output_file = "day6_graph.png"

        with open(output_file, "wb") as file:
            file.write(png_data)

        print("\nGraph image saved:", output_file)

    except Exception as error:

        print("\nPNG rendering unavailable:", error)

        print("Use the Mermaid graph above to visualize the workflow.")


# ==================================================
# TASK 5: TEST EVERY PATH
# Send real messages through every branch
# Save streamed output
# ==================================================

TEST_MESSAGES = [

    {
        "message": "What is the price of Veg Biryani?",
        "expected": "menu"
    },

    {
        "message": "I want to reserve a table for four people tomorrow.",
        "expected": "booking"
    },

    {
        "message": "My food arrived cold and I am unhappy.",
        "expected": "complaint"
    },

    {
        "message": "What is the location of your restaurant?",
        "expected": "other"
    }

]


def test_every_path(app):

    print("\n========== TASK 5: TEST EVERY PATH ==========")

    output_file = "streamed_outputs.txt"

    passed = 0
    failed = 0

    with open(
        output_file,
        "w",
        encoding="utf-8"
    ) as file:

        for i, test in enumerate(TEST_MESSAGES, start=1):

            print(f"\nTEST {i}")

            initial_state = {
                "customer_message": test["message"],
                "route_history": []
            }

            print("Customer:", test["message"])

            # Stream the graph output
            final_state = None

            for event in app.stream(
                initial_state,
                stream_mode="values"
            ):

                final_state = event

                output = (
                    f"\nTEST {i}\n"
                    f"Customer: {test['message']}\n"
                    f"State: {event}\n"
                )

                print("Streamed State:", event)

                file.write(output)

            actual_route = final_state["route_history"][-1]

            if actual_route == test["expected"]:

                passed += 1

                status = "PASS"

            else:

                failed += 1

                status = "FAIL"

            print("Expected Route:", test["expected"])

            print("Actual Route:", actual_route)

            print("Result:", status)

            file.write(f"Expected: {test['expected']}\n")
            file.write(f"Actual: {actual_route}\n")
            file.write(f"Result: {status}\n")

    print("\n========== FINAL REPORT ==========")

    print("Total Tests:", len(TEST_MESSAGES))

    print("Passed:", passed)

    print("Failed:", failed)

    print("Streamed output saved to:", output_file)


# ==================================================
# MAIN FUNCTION
# ==================================================

def main():

    if not os.getenv("OPENAI_API_KEY"):

        print("ERROR: OPENAI_API_KEY NOT FOUND!")

        return

    print("\n🌸 WELCOME TO DAY 6 - BLOSSOMBOT 🌸")

    # Task 1
    show_workflow()

    # Build graph
    app = build_graph()

    # Task 4
    visualize_graph(app)

    # Task 5
    test_every_path(app)

    print("\n===================================")

    print("DAY 6 TASK COMPLETED!")

    print("ROYALE BLOSSOM - BLOSSOMBOT")

    print("===================================")


if __name__ == "__main__":
    main()
