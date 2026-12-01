
# 🌸 DAY 6 - LANGGRAPH, STATE, ROUTER & CONDITIONAL EDGES

**Project:** Royale Blossom - BlossomBot  
**Track:** DriveReady OPC 2026

## 📌 Project Overview

In Day 6, I implemented a graph-based AI workflow for Royale Blossom Restaurant using LangGraph.

BlossomBot identifies customer intent and routes each message to the appropriate handler.

It supports menu questions, table bookings, complaints and general queries.

---

## 1. ✏️ Draw First - Workflow Design

### Objective

Draw the customer support workflow before implementing it in Python.

### Workflow

START → CLASSIFY CUSTOMER MESSAGE → DECISION

Based on customer intent:

- MENU → Menu Handler
- BOOKING → Booking Handler
- COMPLAINT → Complaint Handler
- OTHER → General Handler

All handlers lead to END.

### Decision Point

The customer intent is the decision point.

It is represented using a diamond shape in the flowchart.

### Learning

Planning the workflow before coding helps understand how different branches connect.

---

## 2. 📦 Your State

### Objective

Define the information required by the workflow using TypedDict.

### Implementation

Created `RestaurantState` with these keys:

| Key | Purpose |
|---|---|
| customer_message | Customer's original message |
| intent | Detected customer intent |
| response | Generated assistant response |
| route_history | Records executed workflow nodes |

### Learning

TypedDict defines the structure of the data passed between graph nodes.

---

## 3. 🔀 Your Router

### Objective

Build a customer intent classifier using Literal intents.

### Intents

- `menu`
- `booking`
- `complaint`
- `other`

### Nodes Created

1. classify_node
2. menu_node
3. booking_node
4. complaint_node
5. general_node

### Conditional Edge

Used `add_conditional_edges()` to route customers based on their detected intent.

### Learning

Conditional routing allows a graph to follow different paths depending on the input.

---

## 4. 📊 See It - Graph Visualization

### Objective

Visualize the LangGraph workflow and compare it with the paper drawing.

### Implementation

Used:

```python
app.get_graph().draw_mermaid()
```

For PNG visualization:

```python
from IPython.display import Image, display

display(
    Image(app.get_graph().draw_mermaid_png())
)
```

### Comparison

Compared the generated graph with the original paper workflow.

Checked:

- Start node connection.
- Classifier connection.
- Conditional branches.
- Handler connections.
- End node connections.

### Learning

Graph visualization helps identify missing or incorrect edges.

---

## 5. 🧪 Test Every Path

### Objective

Send at least one customer message through every branch.

### Test Messages

| Customer Message | Expected Path |
|---|---|
| What is the price of Veg Biryani? | Menu |
| I want to reserve a table for four people tomorrow. | Booking |
| My food arrived cold and I am unhappy. | Complaint |
| What is the location of your restaurant? | Other |

### Implementation

Used:

```python
app.stream(
    initial_state,
    stream_mode="values"
)
```

The program records the intermediate workflow states and saves them into `streamed_outputs.txt`.

### Learning

Streaming helps observe how information moves through different nodes in a graph.

---

## 🛠️ Technologies Used

- Python
- LangGraph
- LangChain
- OpenAI API
- TypedDict
- Literal
- Pydantic
- Conditional Routing
- Mermaid Graph Visualization

---

## ⚙️ How to Run

### Step 1: Install Packages

```bash
pip install -U langchain langchain-openai langgraph pydantic
```

### Step 2: Set API Key

Windows PowerShell:

```powershell
$env:OPENAI_API_KEY="your_api_key"
```

### Step 3: Run the Program

```bash
python task.py
```

### Generated Files

- `day6_graph.png` - Workflow visualization.
- `streamed_outputs.txt` - Streamed graph execution results.

---

## 📚 Key Learnings

1. Designed an AI workflow before implementation.
2. Defined graph state using TypedDict.
3. Created intent classification using Literal.
4. Implemented multiple graph nodes.
5. Used conditional edges for routing.
6. Visualized the graph using Mermaid.
7. Tested all customer intent branches.
8. Observed streamed graph execution.

---

## 🚀 Future Enhancements

- Add more customer intent categories.
- Integrate restaurant booking tools.
- Add order management workflows.
- Connect a restaurant database.
- Implement persistent conversation memory.

---

## ✅ DAY 6 COMPLETED

**Project:** BlossomBot - Graph-Based AI Restaurant Assistant

**Business:** Royale Blossom

**Track:** DriveReady OPC 2026

Made with ❤️ using Python and AI.
