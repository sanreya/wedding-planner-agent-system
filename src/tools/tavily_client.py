from tavily import TavilyClient 
from dotenv import load_dotenv
from langchain.tools import tool
from typing import Dict, Any

load_dotenv()

tavily_client = TavilyClient()

@tool
def search_tool(query: str) -> Dict[str, Any]:
    """Search the internet for information on a given topic."""
    return tavily_client.search(query)