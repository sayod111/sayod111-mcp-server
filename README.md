# SAYOD 111 remote MCP server

Connect a client to `https://mcp.sayod111.com/mcp` using Streamable HTTP. Start with the public tool list to inspect available calls. Paid operations require a separately issued API key.

## Clients

Cursor users can merge `clients/cursor.json` into their MCP settings. Claude Desktop users can add the remote endpoint from Connectors when supported, or merge `clients/claude_desktop_config.json` into their desktop configuration with Node and npx installed. Preserve unrelated client entries. The LangGraph and CrewAI examples in `clients/` construct a tool node or an HTTP server configuration without running a model.

## Public resources

- [SAYOD 111](https://sayod111.com/)
- [Data room and sample exports](https://sayod111.com/data-room)
- [Three-domain batch audit](https://sayod111.com/batch-audit)
- [Remote MCP endpoint](https://mcp.sayod111.com/mcp)
