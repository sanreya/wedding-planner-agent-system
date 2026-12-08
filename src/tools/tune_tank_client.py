from langchain_mcp_adapters.client import MultiServerMCPClient

tune_tank_client =  MultiServerMCPClient(
    {
        "tunetank": {
            "transport": "stdio",
            "command": "npx",
            "args": ["-y", "mcp-remote", "https://mcp.tunetank.com"]
        }
    }
)