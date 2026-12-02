
# Day 8 - Multi-Agent Team with Supervisor

## Business
Royale Blossom Restaurant

## 1. Role Cards

### Role Card 1: Customer Agent

- **Job:** Understand the customer's message and extract order details.
- **Tools:** LLM with structured output using Pydantic.
- **Reads:** customer_message.
- **Writes:** order, completed_agents.
- **Approval:** No human approval required for extracting order details.
- **Never:** Never invent a food item or change the customer's requested item.

### Role Card 2: Menu Agent

- **Job:** Check whether the requested food item is available and identify its price.
- **Tools:** Restaurant menu dictionary.
- **Reads:** order.
- **Writes:** menu_valid, menu_message, completed_agents.
- **Approval:** No approval required for checking menu availability.
- **Never:** Never claim that an unavailable item is available or invent a price.

### Role Card 3: Order Agent

- **Job:** Prepare the final order summary after menu validation.
- **Tools:** LLM and restaurant menu dictionary.
- **Reads:** order, menu_valid, menu_message.
- **Writes:** final_response, completed_agents.
- **Approval:** Does not confirm payment or actual booking.
- **Never:** Never prepare a successful order confirmation for an unavailable item.

## 2. Shared State Contract

The `TeamState` TypedDict defines the information shared by all agents.

| Key | Who writes? | Who reads? |
|---|---|---|
| customer_message | Test/customer input | Customer Agent, Supervisor |
| order | Customer Agent | Menu Agent, Order Agent |
| menu_valid | Menu Agent | Order Agent |
| menu_message | Menu Agent | Order Agent, Supervisor |
| next_agent | Supervisor | Graph router |
| completed_agents | Each agent | Supervisor |
| final_response | Order Agent | Test/output |

## 3. Three Agents and Supervisor

The team contains three specialist agents:

1. Customer Agent
2. Menu Agent
3. Order Agent

The Supervisor coordinates the agents.

### Supervisor Code Rules

The supervisor follows this fixed order:

1. Call Customer Agent first.
2. Call Menu Agent second.
3. Call Order Agent third.
4. Finish after all three agents complete their work.
5. Do not call an agent again after it has completed its task.

### Workflow

START
  |
  v
Supervisor
  |
  v
Customer Agent
  |
  v
Supervisor
  |
  v
Menu Agent
  |
  v
Supervisor
  |
  v
Order Agent
  |
  v
Supervisor
  |
  v
END

## 4. Break It on Purpose

For the experiment:

1. Set `USE_CODE_RULES = False`.
2. Run only one customer order.
3. Set `recursion_limit=6`.
4. Check the terminal output.
5. Open `team.log`.

### What happens?

Without the fixed code rules, the supervisor uses an LLM to choose the next agent. It may select an agent that has already completed its task.

If the supervisor keeps delegating instead of finishing, the graph can reach the recursion limit and stop with a `GraphRecursionError`.

### What does team.log show?

The log records:
- Which agent performed an action.
- What the menu agent checked.
- Which agent the supervisor selected next.
- Whether the supervisor selected an already completed agent again.

The repeated supervisor entries help identify unnecessary delegation.

**Note:** The exact sequence depends on the LLM response. It may also select `DONE` before reaching the recursion limit. Record what actually happens during your run.

### Restore the correct workflow

Set:

```python
USE_CODE_RULES = True
```

Use the normal recursion limit of 20 for the five tests.

## 5. Five Business Tests

| Test | Customer message | Expected result |
|---|---|---|
| 1 | My name is Ananya. I want 2 Veg Biryani. | Available, total Rs. 378 |
| 2 | My name is Rahul. I want 1 Paneer Tikka. | Available, total Rs. 199 |
| 3 | My name is Priya. I want 3 Chocolate Brownie. | Available, total Rs. 297 |
| 4 | My name is Kiran. I want 2 Cold Coffee. | Available, total Rs. 238 |
| 5 | My name is Sita. I want 1 Pizza. | Unavailable item message |

### Test Results

Run all five tests and record the actual results:

| Test | Passed / Failed | Notes |
|---|---|---|
| 1 | Fill after running | |
| 2 | Fill after running | |
| 3 | Fill after running | |
| 4 | Fill after running | |
| 5 | Fill after running | |

## Conclusion

I learned how to:
- Define clear responsibilities for specialist agents.
- Share information using TypedDict.
- Coordinate multiple agents with a supervisor.
- Use code rules to control agent execution.
- Identify repeated delegation and recursion-limit errors.
- Maintain an activity log for debugging.
