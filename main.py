from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agent import app as agent_app   # importing our LangGraph agent from agent.py

# ---------- 1. Create the FastAPI app ----------
api = FastAPI(title="Refund Dispute Resolver API")

# Allow our HTML page (running in the browser) to call this API
api.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------- 2. Define the expected input shape ----------
# This tells FastAPI exactly what the frontend must send us.
class RefundRequest(BaseModel):
    message: str   # e.g. "Check refund for order ORD456"


# ---------- 3. Define the endpoint ----------
@api.post("/check-refund")
def check_refund(request: RefundRequest):
    """
    Takes a customer's message, runs it through the LangGraph agent,
    and returns the agent's final decision.
    """
    result = agent_app.invoke({
        "messages": [("user", request.message)]
    })

    # The last message in the conversation is the agent's final answer
    final_message = result["messages"][-1].content

    return {
        "final_answer": final_message
    }


# ---------- 4. Health check endpoint (good practice) ----------
@api.get("/")
def health_check():
    return {"status": "API is running"}