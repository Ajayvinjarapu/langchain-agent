from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent, Tool
from langchain.agents import AgentType
from langchain.tools import tool
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatOpenAI(temperature=0)

@tool
def calculator(input: str) -> str:
    return str(eval(input))

@tool
def word_counter(text: str) -> str:
    return f"Word count: {len(text.split())}"

tools = [calculator, word_counter]
agent = initialize_agent(
    tools,
    llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)
query = input("Ask something: ")
response = agent.run(query)
print(response)