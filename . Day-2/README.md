
# 🌸 DAY 2 - PROMPT ENGINEERING & AI BUSINESS ASSISTANT

### Project: Royale Blossom - BlossomBot
### DriveReady OPC 2026

Welcome to my Day-2 assignment!

In this task, I explored five important AI concepts using a real-world restaurant business example called **Royale Blossom**.

My AI assistant, BlossomBot, helps customers with restaurant orders, menu details, and customer queries.

---

## 📌 Folder Structure

```text
Day-2/
├── task.py
└── README.md
```

---

## 1. 🧩 Prompt Parts

### Objective
Understand how system prompt instructions affect AI responses.

### Implementation

- Created a BASE_PROMPT.
- Removed the RULES section and asked:
  "Can you deliver in 1 hour?"
- Restored the RULES section.
- Asked the same question again.

### Observation

Without rules, the AI has less guidance.

With rules, the AI avoids promising delivery without confirmation.

### Learning

System prompts and rules help control AI behaviour and improve response reliability.

---

## 2. 🎯 Few-Shot Learning

### Objective
Build a customer message classifier using three examples.

### Training Examples

| Message | Category |
|---|---|
| I want two veg biryanis. | ORDER |
| Can I reserve a table? | BOOKING |
| My food arrived cold. | COMPLAINT |

### Testing

Tested the classifier with five new customer messages.

Categories:

- ORDER
- BOOKING
- COMPLAINT
- MENU_QUERY

### Learning

Few-shot learning helps an AI understand a task by providing a small number of examples.

---

## 3. 🧾 JSON Output

### Objective
Extract customer order information in JSON format.

### Required Fields

- name
- item
- qty
- date
- eggless

### Example Input

Hi, I am Ananya. I want 2 eggless chocolate cakes for 2026-12-05.

### Expected Output

```json
{
    "name": "Ananya",
    "item": "Eggless Chocolate Cake",
    "qty": 2,
    "date": "2026-12-05",
    "eggless": true
}
```

### Implementation

Used:

- response_format = json_object
- json.loads()
- try/except
- json.dumps()

### Learning

JSON helps convert AI responses into structured data that Python applications can easily process.

---

## 4. 🧠 Conversation Memory

### Objective
Understand how limited conversation history affects AI memory.

### Configuration

```python
MAX_TURNS = 2
```

### Experiment

1. Told the AI my name is Ananya.
2. Told it that I love chocolate cake.
3. Asked about its favourite dessert.
4. Talked about planning a family dinner.
5. Asked the AI to recall my name.

### Observation

The application stores only the latest two conversation pairs.

The first message containing the name gets removed from the history.

Therefore, the AI may not remember the name.

### Learning

Conversation memory depends on the history supplied to the model. It is not automatically permanent.

---

## 5. 🍽️ My Business - Royale Blossom

### Objective
Build a business-specific AI assistant.

### Business Description

Royale Blossom is a restaurant that provides different food categories and beverages.

### Menu Categories

**Starters**
- Veg Spring Rolls - ₹149
- Paneer Tikka - ₹199
- Crispy Corn - ₹169

**Main Course**
- Veg Biryani - ₹189
- Paneer Butter Masala - ₹229
- Mushroom Fried Rice - ₹179

**Desserts**
- Chocolate Brownie - ₹99
- Gulab Jamun - ₹79
- Eggless Chocolate Cake - ₹349

**Beverages**
- Fresh Lime Soda - ₹69
- Cold Coffee - ₹119
- Mango Milkshake - ₹129

### Functions

`show_menu()`

Displays all menu categories and their prices.

### Custom System Prompt

BlossomBot acts as the official restaurant assistant.

It:
- Recommends food items.
- Answers menu questions.
- Explains prices.
- Uses only the available menu.
- Avoids inventing information.

### Learning

A custom system prompt helps create an AI assistant designed for a particular business.

---

## 🛠️ Technologies Used

- Python
- OpenAI API
- Prompt Engineering
- Few-Shot Learning
- JSON
- Conversation History
- Python Dictionaries
- Exception Handling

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

### Step 3: Run the Python file

```bash
python task.py
```

---

## 📚 Key Learnings

1. Understood the importance of system prompts.
2. Learned how rules influence AI responses.
3. Implemented few-shot classification.
4. Generated and parsed structured JSON.
5. Understood limited conversation memory.
6. Created a business-specific AI assistant.
7. Practised connecting Python applications with an AI API.

---

## 🚀 Future Enhancements

- Add customer order management.
- Integrate a database.
- Add online table reservations.
- Connect BlossomBot to a restaurant website.
- Implement order tracking.

---

## ✅ Day-2 Assignment Completed

**Project:** BlossomBot - AI Restaurant Assistant

**Business:** Royale Blossom

**Track:** DriveReady OPC 2026

Made with ❤️ using Python and AI.
