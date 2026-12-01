
# 🌸 DAY 3 - AI TESTING, PROMPT IMPROVEMENT & AGENTS

**Project:** Royale Blossom - BlossomBot  
**Track:** DriveReady OPC 2026

## 📌 Project Overview

In Day 3, I worked on testing and improving my business-specific AI assistant, BlossomBot.

BlossomBot is an AI assistant developed for Royale Blossom Restaurant. It helps customers with menu questions, food recommendations and restaurant queries.

---

## 1. 🍽️ Your Business

**Business Name:** Royale Blossom  
**Business Type:** Vegetarian Restaurant  
**AI Assistant:** BlossomBot

Created a custom SYSTEM prompt containing:

- Business details
- Restaurant description
- Menu catalogue
- Customer support responsibilities
- Important response rules

The SYSTEM prompt guides BlossomBot to provide helpful and accurate responses.

---

## 2. 🧪 Your Tests

### Objective

Test the AI assistant using 10 customer questions.

### Implementation

Created a `tests.csv` file containing:

- Customer questions
- Expected keywords (`must_include`)

The Python program reads the CSV file and checks whether the expected keyword exists in each AI response.

### Pass Rate Formula

Pass Rate = (Passed Tests / Total Tests) × 100

### Test Results

| Metric | Result |
|---|---|
| Total Questions | 10 |
| Passed Tests | Fill after execution |
| Failed Tests | Fill after execution |
| Pass Rate | Fill after execution |

### Learning

Testing helps identify whether an AI assistant provides the expected information.

---

## 3. 🚀 Improve the Prompt

### Objective

Improve the SYSTEM prompt and compare the results.

### Improvement Made

Added additional instructions:

- Answer questions directly.
- Include exact menu item names.
- Include correct prices.
- Recommend only available items.
- Keep responses clear and useful.

### Comparison

| Metric | Original | Improved |
|---|---|---|
| Temperature | 0.2 | 0.2 |
| Total Tests | 10 | 10 |
| Pass Rate | Fill after execution | Fill after execution |

### Observation

Compared the original and improved pass rates to identify whether the improvement increased or decreased performance.

---

## 4. 🌡️ Switch Temperature to 1.0

### Objective

Understand how temperature affects AI responses.

### Configuration

```python
temperature = 1.0
```

### Experiment

1. Changed temperature to 1.0.
2. Ran all 10 customer questions.
3. Saved the first set of responses.
4. Ran the same questions again.
5. Compared both sets of responses.

### Results

| Metric | Result |
|---|---|
| Temperature | 1.0 |
| First Run | 10 Questions |
| Second Run | 10 Questions |
| Different Responses | Fill after execution |
| Same Responses | Fill after execution |

### Learning

Higher temperature allows more variation in AI responses. The same question may produce different answers across multiple runs, but this is not guaranteed.

---

## 5. 🤖 Agent or Not?

### Objective

Identify three business jobs and classify them.

| Business Job | Classification | Reason |
|---|---|---|
| Calculate customer bill | Plain Code | Python performs calculations. |
| Answer menu questions | One LLM Call | One AI call generates an answer. |
| Handle complete customer orders | Agent | An agent can use tools and multiple steps to complete an order. |

### Learning

**Plain Code:** Performs predefined operations without AI.

**One LLM Call:** Uses one AI request to generate an answer.

**Agent:** Uses AI with tools and multiple steps to complete a task.

---

## 🛠️ Technologies Used

- Python
- OpenAI API
- Prompt Engineering
- CSV
- Temperature Settings
- AI Testing
- LLM Agents

---

## ⚙️ How to Run

### Step 1: Install the package

```bash
pip install openai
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

Make sure `task.py` and `tests.csv` are inside the same Day-3 folder.

---

## 📚 Key Learnings

1. Created a business-specific SYSTEM prompt.
2. Tested an AI assistant using 10 customer questions.
3. Used CSV to store test cases.
4. Calculated AI response pass rates.
5. Improved prompts and compared results.
6. Understood the effect of temperature 1.0.
7. Compared responses across two runs.
8. Understood the difference between plain code, LLM calls and agents.

---

## 🚀 Future Enhancements

- Connect BlossomBot to a restaurant website.
- Add customer order management.
- Implement automated ordering.
- Connect a restaurant database.
- Add real-time order tracking.

---

## ✅ DAY 3 COMPLETED

**Project:** BlossomBot - AI Restaurant Assistant  
**Business:** Royale Blossom  
**Track:** DriveReady OPC 2026

Made with ❤️ using Python and AI.
