"""
test_connection.py
Purpose: Verify that the Groq API key and LangChain connection are working.
"""

import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables from .env file
load_dotenv()


def get_llm() -> ChatGroq:
    """Initialize and return the Groq LLM client."""
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY not found. Check your .env file.")

    return ChatGroq(
        model="llama-3.3-70b-versatile",
        api_key=api_key,
        temperature=0.2,
    )


def main() -> None:
    llm = get_llm()
    response = llm.invoke("Say hello in one sentence.")
    print("✅ Connection successful!")
    print("Response:", response.content)


if __name__ == "__main__":
    main()