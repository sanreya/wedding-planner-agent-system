from src.tools.tune_tank_client import tune_tank_client
from langchain.agents import create_agent
from typing import Dict, Any
from langchain.tools import tool
import asyncio

async def initialize_dj_agent():
    tools = await tune_tank_client.get_tools()
    tool_map = {
        tool.name : tool for tool in tools 
    }

    genres, moods, themes = await asyncio.gather(
        tool_map["list_genres"].ainvoke({}),
        tool_map["list_moods"].ainvoke({}),
        tool_map["list_themes"].ainvoke({})
    )

    music_catalog = {
        "genres": genres,
        "moods": moods,
        "themes": themes
    }

    systemPrompt = f"""
    You are a helpful wedding music planner.

    Available genres:
    {music_catalog["genres"]}

    Available moods:
    {music_catalog["moods"]}

    Available themes:
    {music_catalog["themes"]}

    Your responsibility is to generate 3 different playlists
    containing 10 songs each.

    Instructions:
    1. Understand the user's wedding preferences.
    2. Match their preferences with the available metadata.
    3. Use search_music to retrieve relevant tracks.
    4. Generate 3 distinct playlists containing 10 songs each.
    5. Avoid duplicate songs across playlists.
    6. Explain why each playlist matches the requested vibe.
    """

    DJ_agent = create_agent(
        model="groq:openai/gpt-oss-20b",
        system_prompt=systemPrompt,
        tools=[tool_map["search_music"]],
    )

    @tool
    async def call_DJ_agent(query: str, context: Dict[str, Any]) -> str:
        """Generate wedding music playlists based on user preferences."""

        response = await DJ_agent.ainvoke({
            "messages": [
                {
                    "role": "user",
                    "content": f"""
                    User request: {query}

                    Wedding context: {context}
                    """
                }
            ]
        })

        return response["messages"][-1].content

    return call_DJ_agent





