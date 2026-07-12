# Refund Dispute Resolver — AI Agent

An autonomous AI agent that analyzes customer refund requests, looks up real order data, applies refund policy logic, and returns a decision. Built with LangGraph, FastAPI, and SQLite.

Unlike a simple chatbot, this agent autonomously decides which tools to call (order lookup, refund calculation) based on the customer's request, rather than following a fixed script.

## What it does

1. Customer submits a refund request (e.g. "Check refund for order ORD789")
2. The agent decides it needs to look up the order and queries the database
3. Based on the order's price and purchase date, the agent decides it needs to calculate the refund and applies the refund policy
4. Returns a clear, human-readable decision

## Tech Stack

| Layer | Technology |
|---|---|
| AI Agent Framework | LangGraph |
| LLM | Llama 3.3 70B (via Groq API) |
| Backend API | FastAPI |
| Database | SQLite |
| Frontend | HTML, CSS, JavaScript |

## How the Agent Works

The agent is built as a graph with a cycle. It can call multiple tools in sequence before responding, deciding autonomously at each step.

```
User Message
     |
     v
 [ Agent ] <----------
     |                |
tool call needed?     |
     | yes            |
     v                |
 [ Tools ] ------------
     |
     | no more tools needed
     v
Final Answer
```

Available tools:
- lookup_order(order_id): fetches item, price, purchase date, and status from the database
- calculate_refund(price, days_since_purchase): applies refund policy (full refund within 7 days, 50% within 30 days, none after unless damaged)

## Running the Project Locally

### 1. Clone and set up environment

```
git clone <your-repo-url>
cd refund-agent
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Add your Groq API key

Create a .env file in the root folder:

```
GROQ_API_KEY=your_key_here
```

Get a free key at console.groq.com

### 3. Set up the database

```
python setup_db.py
```

### 4. Start the backend API

```
uvicorn main:api --reload
```

### 5. Open the UI

Open index.html directly in your browser.

## Project Structure

```
refund-agent/
├── agent.py         # LangGraph agent and tools
├── main.py          # FastAPI backend
├── setup_db.py       # Database initialization
├── orders.db          # SQLite database
├── index.html        # Frontend UI
├── .env               # API keys (not committed to Git)
└── README.md
```

## Possible Extensions

- Add a decision audit log for compliance tracking
- Support human-in-the-loop approval for high-value refunds
- Connect to a real order management system instead of SQLite
- <img width="672" height="548" alt="image" src="https://github.com/user-attachments/assets/1fe78fdc-f833-41f9-95e4-c84d1a5cab25" />
<img width="1282" height="602" alt="image" src="https://github.com/user-attachments/assets/4e7cd844-fe05-486c-8121-4a5be68d7539" />

