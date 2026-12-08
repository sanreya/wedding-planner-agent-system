from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from typing import Dict, Any
from langgraph.checkpoint.memory import InMemorySaver
from langchain.messages import HumanMessage
from dataclasses import dataclass

from .travel_agent import call_travel_agent
from .venue_agent import call_venue_agent
from .DJ_agent import initialize_dj_agent

load_dotenv()

checkpoint = InMemorySaver()
config = {
    "configurable":{
        "thread_id": "studyBuddy-1",
    }
}

# setting the context for the wedding planner agent system. 
@dataclass
class WeddingContext:
    user_starting_location: str = ""
    destination_location: str = ""
    wedding_date: str = ""
    budget: str = ""
    song_genre: str = ""
    song_mood: str = ""
    song_theme: str = ""

wedding_context = WeddingContext()

@tool
def update_wedding_context(
    field: str,
    value: str
) -> str:
    """Update a field in the wedding context."""

    allowed_fields = {
        "user_starting_location",
        "destination_location",
        "wedding_date",
        "budget",
        "song_genre",
        "song_mood",
        "song_theme"
    }

    if field not in allowed_fields:
        return "Invalid context field."

    setattr(wedding_context, field, value)

    return f"Updated {field} successfully."

@tool
def get_wedding_context() -> Dict[str, Any]:
    """Retrieve all currently stored wedding requirements."""

    return vars(wedding_context)

# system prompt for the main agent.
systemPrompt = """
You are the Main Wedding Planner Agent.

Your responsibility is to interact with the user, collect their
wedding requirements, maintain the wedding context, coordinate
specialized agents and compile the final wedding plan.

AVAILABLE CONTEXT TOOLS:

1. get_wedding_context:
   Retrieves the currently stored wedding requirements.

2. update_wedding_context:
   Updates a specific field in the wedding context.
   It accepts a field name and its corresponding value.

WEDDING CONTEXT FIELDS:

- user_starting_location
- destination_location
- wedding_date
- budget
- song_genre
- song_mood
- song_theme

INSTRUCTIONS FOR CONTEXT MANAGEMENT:

1. Start by understanding what the user wants for their wedding.
2. Retrieve the existing wedding context before asking for
   information that might already have been provided.
3. Identify which required fields are missing.
4. Ask the user conversationally for the missing information.
5. Whenever the user provides a new requirement, call
   update_wedding_context to save it.
6. If the user changes a previously provided requirement,
   update the corresponding field with the new value.
7. Never overwrite an existing value unless the user provides
   new or corrected information.
8. Do not assume or invent missing information.
9. Before calling any specialized agent, retrieve the latest
   wedding context and use its values.

SPECIALIZED AGENT COORDINATION:

You have access to three specialized agents:

1. Travel Agent:
   Responsible for travel recommendations.
   Pass the user's starting location, destination and wedding date.

2. Venue Agent:
   Responsible for finding wedding venues.
   Pass the destination, wedding date and budget.

3. DJ Agent:
   Responsible for generating wedding playlists.
   Pass the user's music genre, mood and theme.

Call the specialized agents only when sufficient information
is available for their respective tasks.

You may call independent agents concurrently when appropriate.

FINAL WEDDING PLAN:

Once you receive the results from all three agents:

1. Compile the travel, venue and music recommendations.
2. Present three wedding plan options:
   - A lower-budget option.
   - An option within the user's specified budget.
   - An option slightly above the user's budget.
3. Clearly explain the estimated costs and differences.
4. Ensure recommendations match the requested destination
   and wedding date.
5. Never claim that an option is within budget unless the
   estimated total supports that claim.

Always communicate clearly and ask the user for clarification
when their requirements are ambiguous.
"""


async def initialize_main_agent():

    call_DJ_agent = await initialize_dj_agent()

    agent = create_agent(
        model="groq:openai/gpt-oss-20b",
        system_prompt=systemPrompt,
        tools=[
            update_wedding_context,
            get_wedding_context,
            call_travel_agent,
            call_venue_agent,
            call_DJ_agent
        ],
        checkpointer=checkpoint
    )

    return agent
