
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.agents import create_agent

from src.tools import restaurant_tools
from src.prompts import SYSTEM_PROMPT

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing from .env file")

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.3,
    api_key=api_key
)

agent = create_agent(
    model=llm,
    tools=restaurant_tools,
    system_prompt=SYSTEM_PROMPT
)


def chat_with_agent(messages):
    response = agent.invoke({
        "messages": messages
    })

    return response["messages"][-1].content
