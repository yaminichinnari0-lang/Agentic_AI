
# 🌸 DAY 4 - LANGCHAIN TOOLS, PYDANTIC & AGENTS

**Project:** Royale Blossom - BlossomBot  
**Track:** DriveReady OPC 2026

## 📌 Project Overview

In Day 4, I explored how AI agents use tools, structured data and business records to perform real-world tasks.

I developed BlossomBot for Royale Blossom Restaurant.

BlossomBot helps customers check menu items, calculate bills and manage table booking records.

---

## 1. 🛠️ Your Tools

### Objective

Convert two business functions into LangChain tools using the `@tool` decorator.

### Tools Created

**1. check_menu()**

- Checks whether a food item is available.
- Returns the menu price.
- Provides an unavailable message when an item is not found.

**2. calculate_bill()**

- Accepts item name and quantity.
- Calculates the total bill.
- Returns item price and total amount.

### Learning

The `@tool` decorator converts normal Python functions into tools that an AI agent can call.

Clear function names and docstrings help the agent understand when to use each tool.

---

## 2. 📋 Your Record - Pydantic

### Objective

Create a structured record for restaurant table bookings.

### Pydantic Model

Created a `BookingRecord` class containing:

- Customer name
- Phone number
- Number of guests
- Booking date
- Booking time
- Special request

### Implementation

Used:

```python
client.with_structured_output(BookingRecord)
```

Tested the model with five messy customer messages.

### Learning

Pydantic helps convert unstructured customer messages into structured and organized records.

Structured output makes it easier to validate and process customer information.

---

## 3. 📊 Your Sheet

### Objective

Create a booking sheet and a tool to save customer records.

### Implementation

Created a `bookings.csv` file.

The sheet contains:

| Column | Description |
|---|---|
| customer_name | Customer name |
| phone | Phone number |
| guests | Number of guests |
| booking_date | Booking date |
| booking_time | Booking time |
| special_request | Special requirements |

### Tool Created

`log_booking()`

This tool saves customer booking details into the CSV file.

### Learning

A business AI assistant can store structured customer information using tools and Python file handling.

---

## 4. 💥 Break It

### Objective

Understand how tool names and docstrings affect agent tool selection.

### Experiment

**Original Tool**

```python
@tool
def check_menu(item: str):
    """Check menu availability and return its price."""
```

**Modified Tool**

```python
@tool("tool1")
def tool1(item: str):
    """does stuff"""
```

Asked the agent to check whether Paneer Tikka was available.

### Observation

The original tool clearly describes its purpose.

The renamed tool has a vague name and docstring, so the agent may have difficulty selecting it correctly.

After testing, the original tool is used again.

### Learning

Clear tool names and meaningful docstrings are important for reliable agent behaviour.

---

## 5. 🔍 Read the Trace

### Objective

Understand how an AI agent processes a customer request.

### Experiment

Asked BlossomBot:

"Check the price of Veg Biryani and calculate the bill for 2 quantities."

### Implementation

Used:

- `pretty_print()`
- `TraceCounter`
- `on_chat_model_start`
- `on_tool_start`

### Metrics

| Metric | Result |
|---|---|
| Model Calls | Fill after execution |
| Tool Calls | Fill after execution |
| Total Calls | Fill after execution |

### Learning

Tracing helps understand how many model requests and tool executions are required to complete a task.

`pretty_print()` displays the agent conversation and tool execution messages.

---

## 🛠️ Technologies Used

- Python
- LangChain
- LangChain OpenAI
- Pydantic
- CSV
- LLM Tools
- AI Agents
- Structured Output
- Callback Tracing

---

## ⚙️ How to Run

### Step 1: Install packages

```bash
pip install -U langchain langchain-openai pydantic
```

### Step 2: Set API Key

Windows PowerShell:

```powershell
$env:OPENAI_API_KEY="your_api_key"
```

### Step 3: Run the program

```bash
python task.py
```

Make sure `task.py` and `bookings.csv` are in the same folder.

---

## 📚 Key Learnings

1. Converted Python functions into LangChain tools.
2. Created business-specific tools using `@tool`.
3. Built structured records using Pydantic.
4. Used `with_structured_output()` for customer messages.
5. Created a CSV booking sheet.
6. Developed a tool to save booking records.
7. Understood the importance of tool names and docstrings.
8. Explored agent traces and counted model and tool calls.

---

## 🚀 Future Enhancements

- Connect bookings to a real database.
- Add automatic booking confirmation.
- Integrate WhatsApp customer support.
- Build a complete restaurant ordering agent.
- Add customer booking history.

---

## ✅ DAY 4 COMPLETED

**Project:** BlossomBot - AI Restaurant Assistant  
**Business:** Royale Blossom  
**Track:** DriveReady OPC 2026

Made with ❤️ using Python and AI.
