
# 🌸 DAY 5 - CHROMADB, KNOWLEDGE SEARCH & AGENT MEMORY

**Project:** Royale Blossom - BlossomBot  
**Track:** DriveReady OPC 2026

## 📌 Project Overview

In Day 5, I developed a knowledge-based AI assistant for Royale Blossom Restaurant.

BlossomBot uses ChromaDB to store restaurant information and retrieve relevant facts when customers ask questions.

The project also includes an agent with conversation memory, a search tool and testing functionality.

---

## 1. 📚 Your Knowledge

### Objective

Store 15–20 business facts in a ChromaDB collection.

### Implementation

Created 18 facts about Royale Blossom, including:

- Restaurant information.
- Food categories.
- Menu items.
- Menu prices.
- Customer assistance.
- Bill calculations.
- Table bookings.

Each fact is stored as a separate document or chunk.

### Technology Used

- ChromaDB
- OpenAI Embeddings
- LangChain Documents

### Learning

A vector database stores information as embeddings and helps retrieve relevant information based on customer questions.

---

## 2. 🔎 Your Search Tool

### Objective

Create a business-specific search tool.

### Tool Name

`search_restaurant_knowledge()`

### Topics Covered

- Restaurant details.
- Starters.
- Main course.
- Desserts.
- Beverages.
- Menu prices.
- Customer assistance.
- Bill calculations.
- Table booking information.

### Implementation

Used the `@tool` decorator to create a LangChain search tool.

The tool searches the ChromaDB collection and returns the most relevant facts.

### Learning

A search tool allows the AI agent to retrieve business information instead of depending only on its general knowledge.

---

## 3. 🤖 Your Agent with Checkpointer

### Objective

Integrate the search tool into the Day-4 agent and add conversation memory.

### Tools Integrated

1. `check_menu`
2. `calculate_bill`
3. `search_restaurant_knowledge`

### Checkpointer

Used:

```python
InMemorySaver()
```

### Experiment

**Thread 1:**
- Asked the price of Veg Biryani.
- Asked about Paneer Tikka.

**Thread 2:**
- Asked about available desserts.

### Observation

The same thread ID maintains its conversation history.

A different thread ID creates a separate conversation.

### Learning

A checkpointer helps an agent maintain conversation state across multiple interactions.

---

## 4. 💥 Break It - Unknown Questions

### Objective

Test whether BlossomBot invents information that is not present in its knowledge database.

### Experiment

Asked:

"Does Royale Blossom provide free airport pickup and what is the pickup timing?"

This information is not included in the restaurant knowledge.

### Improved RULES

- Answer only using supported business information.
- Never invent policies or services.
- If information is missing, say that it is unavailable.
- Offer to check with the restaurant team.

### Expected Observation

BlossomBot should admit that the information is unavailable instead of making up an answer.

### Learning

Clear rules and knowledge retrieval help reduce unsupported answers.

---

## 5. ✅ Sign-Off - Final Testing

### Objective

Run five business knowledge tests and calculate the pass rate.

### Test Cases

| Question | Expected Keyword |
|---|---|
| Price of Veg Biryani | 189 |
| Price of Paneer Tikka | 199 |
| Price of Chocolate Brownie | 99 |
| Price of Cold Coffee | 119 |
| Price of Eggless Chocolate Cake | 349 |

### Pass Rate Formula

Pass Rate = (Passed Tests / Total Tests) × 100

### Final Test Results

| Metric | Result |
|---|---|
| Total Tests | 5 |
| Passed Tests | Fill after execution |
| Failed Tests | Fill after execution |
| Pass Rate | Fill after execution |
| Target | 80% |

### Learning

Testing helps verify whether the AI assistant retrieves the correct information from its business knowledge database.

---

## 🛠️ Technologies Used

- Python
- LangChain
- LangChain OpenAI
- ChromaDB
- OpenAI Embeddings
- Vector Search
- LangGraph
- Agent Checkpointer

---

## ⚙️ How to Run

### Step 1: Install Packages

```bash
pip install -U langchain langchain-openai langchain-chroma chromadb langgraph pydantic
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

The ChromaDB database is automatically created inside the Day-5 folder.

---

## 📚 Key Learnings

1. Created a business knowledge base with 18 facts.
2. Stored individual facts as separate ChromaDB chunks.
3. Used OpenAI embeddings for semantic search.
4. Created a custom knowledge search tool.
5. Integrated the search tool into an AI agent.
6. Used a checkpointer for conversation memory.
7. Tested separate conversations using different thread IDs.
8. Tested unknown questions to reduce hallucinations.
9. Calculated the final test pass rate.

---

## 🚀 Future Enhancements

- Add more restaurant knowledge.
- Connect ChromaDB to a live restaurant database.
- Add persistent agent memory.
- Integrate real customer booking records.
- Build a complete restaurant support chatbot.

---

## ✅ DAY 5 COMPLETED

**Project:** BlossomBot - Knowledge-Based AI Restaurant Assistant

**Business:** Royale Blossom

**Track:** DriveReady OPC 2026

Made with ❤️ using Python and AI.
