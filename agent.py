"""
agent.py
Purpose: A REAL AI agent that uses tools to check order data (from a real
SQLite database) and calculate refund amounts autonomously.
"""

import os
import sqlite3
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode, tools_condition
from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages

load_dotenv()


# ---------- 1. Tools ----------

@tool
def lookup_order(order_id: str) -> str:
    """Look up an order by its ID from the database to get item, price,
    purchase date, and status."""
    conn = sqlite3.connect("orders.db")
    cursor = conn.cursor()
    cursor.execute(
        "SELECT item, price, days_since_purchase, status FROM orders WHERE order_id = ?",
        (order_id,)
    )
    row = cursor.fetchone()
    conn.close()

    if not row:
        return f"No order found with ID {order_id}."

    item, price, days_since_purchase, status = row
    return (
        f"Order {order_id}: {item}, price ${price}, "
        f"purchased {days_since_purchase} days ago, status: {status}."
    )


@tool
def calculate_refund(price: float, days_since_purchase: int) -> str:
    """Calculate refund amount based on price and how many days since purchase.
    Full refund within 7 days, 50% refund within 30 days, no refund after 30 days
    unless item was damaged."""
    if days_since_purchase <= 7:
        return f"Eligible for full refund: ${price}"
    elif days_since_purchase <= 30:
        return f"Eligible for 50% refund: ${price * 0.5}"
    else:
        return "Not eligible for refund based on standard policy (over 30 days)."


tools = [lookup_order, calculate_refund]


# ---------- 2. State ----------
class AgentState(TypedDict):
    messages: Annotated[list, add_messages]


# ---------- 3. LLM with tools bound to it ----------
def get_llm():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY not found. Check your .env file.")
    llm = ChatGroq(model="llama-3.3-70b-versatile", api_key=api_key, temperature=0)
    return llm.bind_tools(tools)


llm_with_tools = get_llm()


# ---------- 4. Agent node ----------
def agent_node(state: AgentState) -> AgentState:
    """The agent decides: answer directly, or call a tool."""
    response = llm_with_tools.invoke(state["messages"])
    return {"messages": [response]}


# ---------- 5. Build the graph ----------
graph = StateGraph(AgentState)

graph.add_node("agent", agent_node)
graph.add_node("tools", ToolNode(tools))

graph.set_entry_point("agent")
graph.add_conditional_edges("agent", tools_condition)
graph.add_edge("tools", "agent")

app = graph.compile()


# ---------- 6. Run it ----------
if __name__ == "__main__":
    result = app.invoke({
        "messages": [
            (
                "user",
                "Customer wants a refund for order ORD456. "
                "Look up the order, check if it's eligible, and tell me the exact refund amount."
            )
        ]
    })

    for msg in result["messages"]:
        print(f"[{msg.type}] {msg.content}")