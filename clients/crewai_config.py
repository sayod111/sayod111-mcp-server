"""Pass this configuration to a CrewAI Agent using mcps=[server]."""
from crewai.mcp import MCPServerHTTP

server = MCPServerHTTP(url="https://mcp.sayod111.com/mcp", streamable=True)
