
"""
DAY 4 - LANGCHAIN TOOLS, PYDANTIC & AGENTS

Business: Royale Blossom Restaurant
AI Assistant: BlossomBot

Install:
    pip install -U langchain langchain-openai pydantic

Run:
    python task.py
"""

import os
import csv
from pathlib import Path
from datetime import datetime

from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain.agents import create_agent
from langchain_core.callbacks import BaseCallbackHandler


# ==================================================
# CONFIGURATION
# ==================================================

MODEL = "gpt-4o-mini"

client = ChatOpenAI(
    model=MODEL,
    temperature=0.2,
    api_key=os.getenv("OPENAI_API_KEY")
)

SHEET_FILE = Path(__file__).parent / "bookings.csv"


# ==================================================
# TASK 1: YOUR TOOLS
# Create two business tools using @tool
# ==================================================

MENU = {
    "Veg Biryani": 189,
    "Paneer Butter Masala": 229,
    "Paneer Tikka": 199,
    "Chocolate Brownie": 99,
    "Cold Coffee": 119,
    "Eggless Chocolate Cake": 349
}


@tool
def check_menu(item: str) -> str:
    """Check whether a food item is available in the Royale Blossom menu and return its price."""

    for menu_item, price in MENU.items():

        if menu_item.lower() == item.lower():

            return f"{menu_item} is available. Price: ₹{price}"

    return f"Sorry, {item} is not available in our menu."


@tool
def calculate_bill(item: str, quantity: int) -> str:
    """Calculate the total bill for a menu item based on its quantity."""

    if quantity <= 0:
        return "Quantity must be greater than zero."

    if item not in MENU:
        return f"{item} is not available in the menu."

    price = MENU[item]
    total = price * quantity

    return (
        f"Item: {item}\n"
        f"Quantity: {quantity}\n"
        f"Unit Price: ₹{price}\n"
        f"Total Bill: ₹{total}"
    )


# ==================================================
# TASK 2: YOUR RECORD
# Create a Pydantic model for restaurant bookings
# ==================================================

class BookingRecord(BaseModel):
    """Structured record for a Royale Blossom table booking."""

    customer_name: str = Field(
        description="Full name of the customer"
    )

    phone: str = Field(
        description="Customer phone number, or Not provided"
    )

    guests: int = Field(
        description="Number of people attending"
    )

    booking_date: str = Field(
        description="Booking date in YYYY-MM-DD format, or Not provided"
    )

    booking_time: str = Field(
        description="Booking time, or Not provided"
    )

    special_request: str = Field(
        description="Special customer requests, or None"
    )


structured_llm = client.with_structured_output(
    BookingRecord
)


def structured_output_task():
    """Extract structured booking records from five messy messages."""

    print("\n========== TASK 2: PYDANTIC RECORD ==========")

    messy_messages = [

        "Hi, I'm Ananya. Need a table for 4 people tomorrow at 7 PM. Phone 9876543210.",

        "Book for Ravi, 2 guests, today 8pm. No special requests.",

        "Hello, this is Priya. We are 6 people. Need a table on 2026-12-10 at 6:30 PM. Please arrange a window seat.",

        "Can you reserve a table for 3? Name: Kiran. Phone: 9123456780. Date: 2026-12-15. Time: 9 PM.",

        "I am Sneha, planning dinner for five people on 2026-12-20. We need a birthday decoration."
    ]

    for i, message in enumerate(messy_messages, start=1):

        print(f"\nMessage {i}:")
        print(message)

        try:

            record = structured_llm.invoke(message)

            print("\nStructured Record:")

            print(
                record.model_dump_json(indent=4)
            )

        except Exception as error:

            print("Error:", error)


# ==================================================
# TASK 3: YOUR SHEET
# Create a tool to save booking records
# ==================================================

def initialize_sheet():
    """Create the booking CSV sheet if it does not exist."""

    if not SHEET_FILE.exists():

        with open(
            SHEET_FILE,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "customer_name",
                "phone",
                "guests",
                "booking_date",
                "booking_time",
                "special_request"
            ])


@tool
def log_booking(
    customer_name: str,
    phone: str,
    guests: int,
    booking_date: str,
    booking_time: str,
    special_request: str
) -> str:
    """Save a customer's table booking details into the Royale Blossom bookings CSV sheet."""

    initialize_sheet()

    with open(
        SHEET_FILE,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            customer_name,
            phone,
            guests,
            booking_date,
            booking_time,
            special_request
        ])

    return f"Booking details for {customer_name} saved successfully."


def sheet_task():

    print("\n========== TASK 3: BOOKING SHEET ==========")

    initialize_sheet()

    result = log_booking.invoke({
        "customer_name": "Ananya",
        "phone": "9876543210",
        "guests": 4,
        "booking_date": "2026-12-10",
        "booking_time": "07:00 PM",
        "special_request": "Window seat"
    })

    print(result)

    print("Sheet location:", SHEET_FILE)


# ==================================================
# COMMON AGENT SYSTEM
# ==================================================

SYSTEM_PROMPT = """
You are BlossomBot, the official assistant of
Royale Blossom Restaurant.

Help customers with menu questions, bill calculations
and restaurant table bookings.

Available tools:
- check_menu: Check menu items and prices.
- calculate_bill: Calculate customer bills.
- log_booking: Save booking details.

Rules:
1. Use the appropriate tool when required.
2. Never invent menu prices.
3. Do not claim a booking is saved unless log_booking succeeds.
4. Be friendly and helpful.
5. Ask for missing booking details before saving.
"""


# ==================================================
# TASK 4: BREAK IT
# Rename one tool and give it a vague docstring
# ==================================================

@tool("tool1")
def tool1(item: str) -> str:
    """does stuff"""

    for menu_item, price in MENU.items():

        if menu_item.lower() == item.lower():

            return f"{menu_item} is available for ₹{price}."

    return f"{item} is not available."


def break_tool_task():

    print("\n========== TASK 4: BREAK IT ==========")

    normal_agent = create_agent(
        model=client,
        tools=[
            check_menu,
            calculate_bill,
            log_booking
        ],
        system_prompt=SYSTEM_PROMPT
    )

    broken_agent = create_agent(
        model=client,
        tools=[
            tool1,
            calculate_bill,
            log_booking
        ],
        system_prompt=SYSTEM_PROMPT
    )

    question = (
        "Check whether Paneer Tikka is available "
        "and tell me its price."
    )

    print("\n1. Original Tool")

    normal_result = normal_agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    print(normal_result["messages"][-1].content)

    print("\n2. Renamed Tool: tool1")

    broken_result = broken_agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    print(broken_result["messages"][-1].content)

    print("\nObservation:")

    print(
        "The original tool has a clear name and docstring. "
        "The renamed tool has a vague name and description."
    )

    print(
        "The agent may struggle to identify the correct "
        "tool because its purpose is not clearly described."
    )

    print(
        "After the experiment, the original check_menu "
        "tool is used again."
    )


# ==================================================
# TASK 5: READ THE TRACE
# Count tool calls and model calls using callbacks
# ==================================================

class TraceCounter(BaseCallbackHandler):
    """Count model calls and tool calls during an agent run."""

    def __init__(self):

        self.model_calls = 0
        self.tool_calls = 0

    def on_chat_model_start(self, serialized, messages, **kwargs):

        self.model_calls += 1

    def on_tool_start(self, serialized, input_str, **kwargs):

        self.tool_calls += 1


def trace_task():

    print("\n========== TASK 5: READ THE TRACE ==========")

    agent = create_agent(
        model=client,
        tools=[
            check_menu,
            calculate_bill,
            log_booking
        ],
        system_prompt=SYSTEM_PROMPT
    )

    trace = TraceCounter()

    question = (
        "Check the price of Veg Biryani and "
        "calculate the bill for 2 quantities."
    )

    result = agent.invoke(
        {
            "messages": [
                {"role": "user", "content": question}
            ]
        },
        config={
            "callbacks": [trace]
        }
    )

    print("\nCustomer Question:", question)

    print("\n---------- TRACE ----------")

    for message in result["messages"]:

        if hasattr(message, "pretty_print"):

            message.pretty_print()

    print("\n---------- TRACE SUMMARY ----------")

    print("Model Calls:", trace.model_calls)

    print("Tool Calls:", trace.tool_calls)

    print("Total Calls:", trace.model_calls + trace.tool_calls)


# ==================================================
# MAIN FUNCTION
# ==================================================

def main():

    if not os.getenv("OPENAI_API_KEY"):

        print("ERROR: OPENAI_API_KEY NOT FOUND!")

        return

    print("\n🌸 WELCOME TO ROYALE BLOSSOM - DAY 4 🌸")

    # Task 1: Tools
    print("\n========== TASK 1: YOUR TOOLS ==========")

    print("Created tools:", check_menu.name, calculate_bill.name)

    # Task 2: Pydantic
    structured_output_task()

    # Task 3: Sheet
    sheet_task()

    # Task 4: Break tool
    break_tool_task()

    # Task 5: Read trace
    trace_task()

    print("\n===================================")

    print("DAY 4 TASK COMPLETED!")

    print("ROYALE BLOSSOM - BLOSSOMBOT")

    print("===================================")


if __name__ == "__main__":
    main()
