from unittest import result
from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from tavily import TavilyClient
#tavily = TavilyClient()

@tool
def search(query:str) -> str:
    """
    Tool to search the web for information
    Args:
        query: The query to search for
    Returns:
        The search result
    """
    print(f"Searching for: {query}")
    return tavily.search(query=query)


from langchain_tavily import TavilySearch

llm = ChatOpenAI()
tools = [search]
#tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)
def main():
    print("Hello from agenticprojects!")
    results = agent.invoke({"messages":HumanMessage(content="Search for 5 jobs on linkedin in the Greater Toronto Area for AI Engineers/DevOps roles")})
    print(results)


if __name__ == "__main__":
    main()
