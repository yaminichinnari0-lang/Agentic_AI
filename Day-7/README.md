
# Day 7 - Human-in-the-Loop Approval Workflow

## Business
Royale Blossom Restaurant

## 1. Project Setup

Created a separate Day-7 folder with:
- task.py
- README.md
- .gitignore
- .env.example

Created a virtual environment using:

```bash
python -m venv .venv
```

Activated it on Windows:

```bash
.venv\Scripts\activate
```

Installed the required packages:

```bash
pip install langgraph langchain-openai pydantic python-dotenv
```

Created a `.env` file in the project root:

```env
OPENAI_API_KEY=your_api_key_here
```

The `.env` file contains the secret API key and must never be uploaded to GitHub.

## 2. Role Split

**Customer Agent:** BlossomBot talks to customers, understands their food orders, and prepares structured order details.

**Order Manager:** The Order Manager checks the prepared order, asks for human approval, and saves only approved orders.

## 3. Pydantic Handoff Model

The `OrderHandoff` Pydantic model transfers order information between the two roles.

It contains:
- customer_name
- item
- quantity
- price_per_item
- total_amount

This ensures that the order details follow a clear structure.

## 4. Four-Node Approval Graph

The graph contains four nodes:

1. `customer_agent` - Collects and structures customer order details.
2. `approval_node` - Uses `interrupt()` to pause and request human approval.
3. `save_order` - Saves the order to orders.csv if approved.
4. `reject_order` - Rejects the order if approval is denied.

### Workflow

START
  |
  v
Customer Agent
  |
  v
Approval Node
  |
  v
Human Decision
  |
  +------ YES ------> Save Order ------> END
  |
  +------ NO -------> Reject Order ----> END

### Test Results

**YES path:**
- Submitted an order for 2 Veg Biryani.
- Approved the order.
- The order was saved in orders.csv.
- Status: Approved.

**NO path:**
- Submitted an order for 1 Paneer Tikka.
- Rejected the order.
- The order was not saved.
- Status: Rejected.

## 5. Break It on Purpose

For this experiment, I moved the `save_order` operation before `interrupt()` inside the approval node.

Then I ran the workflow and approved an order once.

### What happened?

LangGraph resumes an interrupted node from its beginning. Therefore, when the workflow resumed, the code before `interrupt()` ran again.

As a result, the same order was saved twice in the CSV file.

This demonstrates why side effects such as saving files or making payments should not happen before an interrupt.

### Correction

I moved `save_order` back into its own separate node after the approval decision.

Now the order is saved only when the human approves it.

## Conclusion

I learned how to:
- Separate customer-facing and order-processing roles.
- Pass structured data using Pydantic.
- Pause a graph using `interrupt()`.
- Resume a graph using `Command(resume=...)`.
- Route approved and rejected orders.
- Understand why side effects before an interrupt can cause duplicate records.
