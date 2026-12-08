from langchain_mcp_adapters.client import MultiServerMCPClient

client = MultiServerMCPClient(
    {
    "servers": {
        "kiwi": {
        "type": "http",
        "url": "https://mcp.kiwi.com"
        }
    }
    }
)