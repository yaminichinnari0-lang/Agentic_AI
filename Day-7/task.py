
import csv
import os
from pathlib import Path
from typing import Literal, TypedDict

from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command


# Load API key from .env
load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
ORDERS_FILE = BASE_DIR / "orders.csv"

# LLM setup
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)


# 1. Pydantic model: data passed between the two roles
class OrderHandoff(BaseModel):
    customer_name: str = Field(description="Customer name")
    item: str = Field(description="Food item ordered")
    quantity: int = Field(description="Number of items")
    price_per_item: float = Field(description="Price of one item in rupees")
    total_amount: float = Field(description="Total order amount in rupees")


# State shared by all graph nodes
class OrderState(TypedDict, total=False):
    customer_message: str
    order: OrderHandoff
    approved: bool
    status: str
    message: str


# ROLE 1: Talks to the customer and prepares the order details.
def customer_agent(state: OrderState):
    structured_llm = llm.with_structured_output(OrderHandoff)

    order = structured_llm.invoke(
        [
            (
                "system",
                """
                You are BlossomBot, the customer-facing assistant
                of Royale Blossom restaurant.

                Extract the customer's name, food item and quantity.
                Use these menu prices:
                Veg Biryani: 189
                Paneer Tikka: 199
                Chocolate Brownie: 99

                Calculate the total amount.
                Do not invent missing customer details.
                """
            ),
            ("human", state["customer_message"])
        ]
    )

    print("\nCustomer Agent prepared this order:")
    print(order.model_dump())

    return {"order": order}


# ROLE 2: Checks the order and asks a human for approval.
def approval_node(state: OrderState):
    order = state["order"]

    decision = interrupt(
        {
            "message": "Please approve or reject this order.",
            "customer_name": order.customer_name,
            "item": order.item,
            "quantity": order.quantity,
            "total_amount": order.total_amount
        }
    )

    if isinstance(decision, dict):
        approved = decision.get("approved", False)
    else:
        approved = decision

    return {"approved": bool(approved)}


# Node 3: Saves the order only after approval.
def save_order(state: OrderState):
    order = state["order"]

    file_exists = ORDERS_FILE.exists()

    with open(ORDERS_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(
                [
                    "customer_name",
                    "item",
                    "quantity",
                    "price_per_item",
                    "total_amount",
                    "status"
                ]
            )

        writer.writerow(
            [
                order.customer_name,
                order.item,
                order.quantity,
                order.price_per_item,
                order.total_amount,
                "Approved"
            ]
        )

    print("\nOrder saved successfully!")
    return {
        "status": "Approved",
        "message": "Your order has been approved and saved."
    }


# Node 4: Handles rejected orders.
def reject_order(state: OrderState):
    print("\nOrder was rejected.")
    return {
        "status": "Rejected",
        "message": "Your order was not saved because approval was denied."
    }


# Conditional routing after human approval
def approval_router(state: OrderState) -> Literal["save_order", "reject_order"]:
    if state["approved"]:
        return "save_order"
    return "reject_order"


# Build the four-node graph
def build_graph():
    graph = StateGraph(OrderState)

    graph.add_node("customer_agent", customer_agent)
    graph.add_node("approval_node", approval_node)
    graph.add_node("save_order", save_order)
    graph.add_node("reject_order", reject_order)

    graph.add_edge(START, "customer_agent")
    graph.add_edge("customer_agent", "approval_node")

    graph.add_conditional_edges(
        "approval_node",
        approval_router,
        {
            "save_order": "save_order",
            "reject_order": "reject_order"
        }
    )

    graph.add_edge("save_order", END)
    graph.add_edge("reject_order", END)

    return graph.compile(checkpointer=InMemorySaver())


# Run one order and test either YES or NO path.
def test_order(app, customer_message, approved, thread_id):
    config = {"configurable": {"thread_id": thread_id}}

    print("\n--------------------------------")
    print("Starting order:", customer_message)
    print("--------------------------------")

    # First run stops at interrupt()
    result = app.invoke(
        {"customer_message": customer_message},
        config=config
    )

    print("\nHuman approval required:")
    for interruption in result.get("__interrupt__", []):
        print(interruption.value)

    # Resume graph with the human's decision
    final_result = app.invoke(
        Command(resume={"approved": approved}),
        config=config
    )

    print("\nFinal result:")
    print(final_result.get("message"))
    print("Status:", final_result.get("status"))


if __name__ == "__main__":
    if not os.getenv("OPENAI_API_KEY"):
        raise ValueError("OPENAI_API_KEY is missing. Add it to your .env file.")

    app = build_graph()

    # Test YES path
    test_order(
        app,
        "My name is Ananya. I want 2 Veg Biryani.",
        True,
        "order-yes-001"
    )

    # Test NO path
    test_order(
        app,
        "My name is Rahul. I want 1 Paneer Tikka.",
        False,
        "order-no-001"
    )
