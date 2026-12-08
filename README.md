# 💍 Wedding Planner Agent System

An AI-powered multi-agent wedding planner built with Python, LangChain, LangGraph, and MCP. The system helps users plan their weddings by coordinating specialized AI agents for travel, venue discovery, and music recommendations.

Instead of interacting with multiple services individually, users can communicate with a single AI assistant that gathers their requirements, delegates tasks to specialized agents, and compiles the results into a wedding plan.

## ✨ Features

- **Centralized Wedding Planning:** A main agent interacts with users, collects wedding requirements, and maintains shared wedding context.
- **Travel Recommendations:** A specialized travel agent searches for travel options based on the starting location, destination, wedding date, and budget.
- **Venue Discovery:** A venue agent searches for suitable wedding venues based on the user's requirements.
- **AI-Powered Music Planning:** A DJ agent uses the TuneTank MCP server to discover music and generate three distinct playlists with 10 songs each.
- **Budget-Based Planning:** Combines recommendations into three options:
  - Lower-budget option
  - Option within the specified budget
  - Slightly above-budget option
- **Conversation Memory:** Uses LangGraph checkpointing to maintain conversation history across user interactions.

## 🏗️ Architecture

The system follows a multi-agent architecture in which a central agent coordinates specialized agents.

```mermaid
flowchart TD
    A[User] --> B[Main Wedding Planner Agent]
    B <--> C[Wedding Context]
    B --> D[Travel Agent]
    B --> E[Venue Agent]
    B --> F[DJ Agent]
    D --> G[Tavily Search]
    E --> G
    F --> H[TuneTank MCP Server]
    D --> I[Travel Recommendations]
    E --> J[Venue Recommendations]
    F --> K[Three Music Playlists]
    I --> L[Main Agent Compiles Results]
    J --> L
    K --> L
    L --> M[Three Wedding Plan Options]
```

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | Agent creation and tool integration |
| LangGraph | Conversation checkpointing and agent orchestration |
| Groq | LLM inference |
| Tavily | Web search for travel and venue discovery |
| MCP | Integration with external music tools |
| TuneTank | Music discovery |
| uv | Python dependency and environment management |

## 📁 Project Structure

```text
wedding-planner-agent-system/
│
├── src/
│   ├── main.py
│   │
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── main_agent.py
│   │   ├── travel_agent.py
│   │   ├── venue_agent.py
│   │   └── DJ_agent.py
│   │
│   └── tools/
│       ├── __init__.py
│       ├── tavily_client.py
│       └── tune_tank_client.py
│
├── .env
├── .gitignore
├── pyproject.toml
└── uv.lock
```

## ⚙️ Getting Started

### Prerequisites

- Python
- [uv](https://docs.astral.sh/uv/)
- Node.js and npm (for the TuneTank MCP server integration)
- Groq API key
- Tavily API key

### 1. Clone the repository

```bash
git clone https://github.com/sanreya/wedding-planner-agent-system.git

cd wedding-planner-agent-system
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Add any additional credentials required by your MCP server configuration.

### 4. Run the application

```bash
uv run python -m src.main
```

## 🔄 How It Works

1. **Requirement Gathering:** The main agent interacts with the user to collect wedding details such as starting location, destination, wedding date, budget, and music preferences.
2. **Context Management:** User requirements are stored in a centralized wedding context.
3. **Agent Delegation:** The main agent delegates relevant tasks to the travel, venue, and DJ agents.
4. **Information Retrieval:** Specialized agents use their respective tools to retrieve travel options, venue recommendations, and music tracks.
5. **Plan Compilation:** The main agent combines the results and presents three wedding planning options based on budget.

## 🚀 Future Improvements

- Implement persistent, per-user wedding context using LangGraph state.
- Improve parallel execution of independent specialized agents.
- Add structured outputs for better coordination between agents.
- Introduce cost estimation and budget validation across recommendations.
- Add a user interface for an interactive wedding planning experience.

## 👩‍💻 Author

**Sanjana N Athreya**

[GitHub](https://github.com/sanreya)
