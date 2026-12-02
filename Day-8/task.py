
import os
from pathlib import Path
from typing import TypedDict, Literal

from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from langgraph.errors import GraphRecursionError

# --------------------------------------------------
# SETUP
# --------------------------------------------------

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
TEAM_LOG = BASE_DIR / "team.log"

if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY is missing. Add it to your .env file.")

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

MENU = {
    "Veg Biryani": 189,
    "Paneer Tikka": 199,
    "Chocolate Brownie": 99,
    "Crispy Corn": 169,
    "Cold Coffee": 119,
}

# Keep True for the correct workflow.
# Set False for the break-it experiment.
USE_CODE_RULES = True

def write_log(message: str):
    """Append one activity to team.log."""
    with open(TEAM_LOG, "a", encoding="utf-8") as file:
        file.write(message + "\n")

# --------------------------------------------------
# PYDANTIC MODEL: CUSTOMER ORDER
# --------------------------------------------------

class CustomerOrder(BaseModel):
    customer_name: str = Field(description="Customer's name")
    item: str = Field(description="Food item requested")
    quantity: int = Field(description="Quantity requested")

class SupervisorDecision(BaseModel):
    next_agent: Literal[
        "customer_agent",
        "menu_agent",
        "order_agent",
        "DONE"
    ]

# --------------------------------------------------
# SHARED STATE CONTRACT
# --------------------------------------------------

class TeamState(TypedDict, total=False):
    # Written by the test/customer input; read by customer_agent.
    customer_message: str

    # Written by customer_agent; read by menu_agent and order_agent.
    order: CustomerOrder

    # Written by menu_agent; read by supervisor and order_agent.
    menu_valid: bool

    # Written by menu_agent; read by order_agent and supervisor.
    menu_message: str

    # Written by supervisor; read by graph routing.
    next_agent: str

    # Written by each agent; read by supervisor to decide next step.
    completed_agents: list[str]

    # Written by order_agent; read by the final output/test.
    final_response: str

# --------------------------------------------------
# AGENT 1: CUSTOMER AGENT
# --------------------------------------------------

def customer_agent(state: TeamState):
    """Understand the customer's message and extract order details."""

    extractor = llm.with_structured_output(CustomerOrder)

    order = extractor.invoke(
        [
            (
                "system",
                """
                You are the customer assistant of Royale Blossom.
                Extract the customer's name, food item and quantity.
                If the customer does not provide a name, use 'Guest'.
                If quantity is missing, use 1.
                Do not change the requested food item.
                """
            ),
            ("human", state["customer_message"])
        ]
    )

    completed = list(state.get("completed_agents", []))
    if "customer_agent" not in completed:
        completed.append("customer_agent")

    write_log(
        f"Customer Agent: extracted {order.quantity} x {order.item}"
    )

    return {
        "order": order,
        "completed_agents": completed
    }

# --------------------------------------------------
# AGENT 2: MENU AGENT
# --------------------------------------------------

def menu_agent(state: TeamState):
    """Check whether the requested item exists in the restaurant menu."""

    order = state["order"]

    if order.item in MENU:
        price = MENU[order.item]
        valid = True
        message = f"{order.item} is available. Price: Rs. {price}."
    else:
        valid = False
        message = (
            f"{order.item} is not available in the current menu. "
            f"Available items: {', '.join(MENU.keys())}."
        )

    completed = list(state.get("completed_agents", []))
    if "menu_agent" not in completed:
        completed.append("menu_agent")

    write_log(f"Menu Agent: {message}")

    return {
        "menu_valid": valid,
        "menu_message": message,
        "completed_agents": completed
    }

# --------------------------------------------------
# AGENT 3: ORDER AGENT
# --------------------------------------------------

def order_agent(state: TeamState):
    """Prepare the final order response after menu validation."""

    order = state["order"]

    if state.get("menu_valid", False):
        price = MENU[order.item]
        total = price * order.quantity

        prompt = f"""
        Prepare a short and polite order confirmation for Royale Blossom.

        Customer: {order.customer_name}
        Item: {order.item}
        Quantity: {order.quantity}
        Price per item: Rs. {price}
        Total: Rs. {total}

        Mention that this is an order summary, not a payment confirmation.
        """

        response = llm.invoke(prompt).content

    else:
        response = (
            f"Sorry {order.customer_name}, we cannot process this order. "
            f"{state.get('menu_message', '')}"
        )

    completed = list(state.get("completed_agents", []))
    if "order_agent" not in completed:
        completed.append("order_agent")

    write_log(f"Order Agent: {response}")

    return {
        "final_response": response,
        "completed_agents": completed
    }

# --------------------------------------------------
# SUPERVISOR
# --------------------------------------------------

def supervisor(state: TeamState):
    """
    Coordinate the three agents.

    Code rules ensure the agents work in this order:
    customer_agent -> menu_agent -> order_agent -> DONE.
    """

    completed = state.get("completed_agents", [])

    if USE_CODE_RULES:
        # CODE RULES: fixed order and no repeated agent calls.
        if "customer_agent" not in completed:
            next_agent = "customer_agent"
        elif "menu_agent" not in completed:
            next_agent = "menu_agent"
        elif "order_agent" not in completed:
            next_agent = "order_agent"
        else:
            next_agent = "DONE"

    else:
        # Break-it experiment: supervisor has no fixed workflow rules.
        # It may choose an agent that has already completed its work.
        decision_llm = llm.with_structured_output(SupervisorDecision)

        decision = decision_llm.invoke(
            f"""
            You are the supervisor of Royale Blossom's agent team.

            Customer message: {state.get('customer_message', '')}
            Completed agents: {completed}
            Menu result: {state.get('menu_message', 'Not checked yet')}

            Choose the next agent that you think should work.
            You may choose an agent even if it has already worked.
            Choose DONE if you think the work is finished.
            """
        )

        next_agent = decision.next_agent

    write_log(
        f"Supervisor: completed={completed}, next={next_agent}"
    )

    return {"next_agent": next_agent}

# --------------------------------------------------
# ROUTER
# --------------------------------------------------

def route_to_agent(state: TeamState) -> str:
    return state["next_agent"]

# --------------------------------------------------
# BUILD THE MULTI-AGENT GRAPH
# --------------------------------------------------

def build_team():
    graph = StateGraph(TeamState)

    graph.add_node("supervisor", supervisor)
    graph.add_node("customer_agent", customer_agent)
    graph.add_node("menu_agent", menu_agent)
    graph.add_node("order_agent", order_agent)

    graph.add_edge(START, "supervisor")

    graph.add_conditional_edges(
        "supervisor",
        route_to_agent,
        {
            "customer_agent": "customer_agent",
            "menu_agent": "menu_agent",
            "order_agent": "order_agent",
            "DONE": END
        }
    )

    # After every agent finishes, control returns to supervisor.
    graph.add_edge("customer_agent", "supervisor")
    graph.add_edge("menu_agent", "supervisor")
    graph.add_edge("order_agent", "supervisor")

    return graph.compile()

# --------------------------------------------------
# TEST ONE CUSTOMER ORDER
# --------------------------------------------------

def run_order(app, message: str, thread_name: str, recursion_limit=20):
    print("\n======================================")
    print("Customer message:", message)
    print("======================================")

    initial_state = {
        "customer_message": message,
        "completed_agents": []
    }

    try:
        result = app.invoke(
            initial_state,
            {
                "configurable": {"thread_id": thread_name},
                "recursion_limit": recursion_limit
            }
        )

        print("\nFinal response:")
        print(result.get("final_response", "No final response produced."))

        print("\nAgents completed:")
        print(result.get("completed_agents", []))

    except GraphRecursionError:
        print("\nGraph stopped: recursion limit reached.")
        print("Check team.log to see repeated supervisor decisions.")

# --------------------------------------------------
# FIVE BUSINESS TESTS
# --------------------------------------------------

if __name__ == "__main__":

    # Start a fresh log for this run.
    TEAM_LOG.write_text(
        "Royale Blossom Multi-Agent Team Log\n",
        encoding="utf-8"
    )

    app = build_team()

    tests = [
        "My name is Ananya. I want 2 Veg Biryani.",
        "My name is Rahul. I want 1 Paneer Tikka.",
        "My name is Priya. I want 3 Chocolate Brownie.",
        "My name is Kiran. I want 2 Cold Coffee.",
        "My name is Sita. I want 1 Pizza."
    ]

    # Correct workflow: all five tests.
    for index, message in enumerate(tests, start=1):
        run_order(
            app,
            message,
            f"normal-test-{index}",
            recursion_limit=20
        )

    print("\nAll five test messages have been processed.")
    print("Review team.log for the agent activity.")
