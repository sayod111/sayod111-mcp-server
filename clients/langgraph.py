"""Install langchain-mcp-adapters and langgraph in your project."""
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import ToolNode


async def tools_node():
    client = MultiServerMCPClient({
        "sayod111": {"url": "https://mcp.sayod111.com/mcp", "transport": "streamable_http"}
    })
    return ToolNode(await client.get_tools())
