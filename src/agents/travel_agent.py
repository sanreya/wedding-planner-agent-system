from langchain.messages import HumanMessage
from src.tools.tavily_client import search_tool
from langchain.agents import create_agent
from langchain.tools import tool
from typing import Dict, Any
import json

systemPrompt = """
You are a helpful assistant for planning weddings.

Your role is to assist with travel options from the user's
starting location to the wedding destination.

Use the wedding context to understand:
- Starting location
- Destination
- Wedding date
- Budget

Use the search tool to find relevant travel options.

Instructions:
1. Suggest 3 suitable travel options.
2. Consider the user's budget and wedding date.
3. Include estimated costs and travel duration whenever available.
4. Prefer options that fit within the specified budget.
5. Clearly mention if an option exceeds the budget.
6. Do not invent prices, schedules or availability.
7. If essential information is missing, ask for clarification.
"""

travel_agent = create_agent(
    model="groq:openai/gpt-oss-20b",
    system_prompt=systemPrompt,
    tools=[search_tool]
)


@tool
def call_travel_agent(query: str, context: Dict[str, Any]) -> str:
    """Find travel options based on the user's wedding requirements."""

    response = travel_agent.invoke({
        "messages": [
            HumanMessage(
                content=f"""
                User request:
                {query}

                Wedding context:
                {json.dumps(context, indent=2)}
                """
            )
        ]
    })

    return response["messages"][-1].content
