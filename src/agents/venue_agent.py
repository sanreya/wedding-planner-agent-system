
from src.tools.tavily_client import search_tool
from langchain.agents import create_agent
from langchain.tools import tool
from typing import Dict, Any
import json

systemPrompt = """
You are a helpful wedding venue research assistant.

Your responsibility is to find suitable wedding venues
using web search.

Instructions:
1. Use the provided wedding context to understand the requirements.
2. Find venues in the specified destination.
3. Consider the wedding date and budget.
4. Provide relevant venue options.
5. Include estimated costs wherever available.
6. Never invent prices or availability.
7. Return the venue name, location, pricing and source URLs.
"""

venue_agent = create_agent(
    model="groq:openai/gpt-oss-20b",
    system_prompt=systemPrompt,
    tools=[search_tool]
)


@tool
async def call_venue_agent(
    query: str,
    context: Dict[str, Any]
) -> str:
    """Find wedding venues based on the user's requirements."""

    response = await venue_agent.ainvoke({
        "messages": [{
            "role": "user",
            "content": f"""
            User request:
            {query}

            Wedding context:
            {json.dumps(context, indent=2)}
            """
        }]
    })

    return response["messages"][-1].content
