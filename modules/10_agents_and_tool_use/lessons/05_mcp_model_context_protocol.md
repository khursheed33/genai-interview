# Lesson 05 — MCP (Model Context Protocol)

## Why it matters

Agents need a standard way to discover and use external tools and data. **MCP** is an open protocol for connecting model applications to tool servers and resources.

## Prerequisites

- [Lesson 03 — Tool Calling Deep Dive](03_tool_calling_deep_dive.md)
- [Module 7: Tool Calling Assistant](../../07_working_with_llms_locally/notebooks/06_tool_calling_assistant.py)

## Key terms

- **MCP (Model Context Protocol)**: An open protocol for connecting AI applications to tools, data sources, and prompts.
- **MCP host**: The application that uses MCP clients (e.g., an IDE or assistant app).
- **MCP client**: Component that connects to an MCP server.
- **MCP server**: Process that exposes tools/resources/prompts over MCP.
- **Tool (MCP)**: An executable function exposed by an MCP server.
- **Resource**: Readable context/data exposed by a server (like a file or document).
- **Prompt template**: Reusable prompt exposed by a server.
- **Transport**: Communication channel (local stdio or HTTP/SSE in many setups).
- **Discovery**: Listing available tools/resources from a server.
- **Capability negotiation**: Agreeing on supported features between client and server.

## Intuition

MCP is like USB for AI tools: a standard plug so one host can use many tool servers.

```text
Host app -> MCP client -> MCP server -> tools/resources/prompts
```

## Formal explanation

Typical flow:
1. Host starts/connects to servers.
2. Client discovers capabilities (tools/resources).
3. Model requests a tool call.
4. Client sends call to server and returns result.
5. Host enforces permissions and approvals.

Security considerations:
- Servers are trusted code; vet them.
- Tool outputs are untrusted data; never treat them as instructions.
- Least privilege still applies.

A local conceptual config (reference; not executed):

```json
{
  "mcpServers": {
    "local-files": {
      "command": "python",
      "args": ["my_mcp_server.py"]
    }
  }
}
```

## Worked example

An MCP server exposes:
- tool `search_notes(query)`
- resource `note://vpn-policy`
- prompt `summarize_note`

An agent asks the host for tools, calls `search_notes("VPN")`, then requests resource `note://vpn-policy`, and finally uses the `summarize_note` template.

## Code example

Run: `python modules/10_agents_and_tool_use/notebooks/05_mcp_concept_sim.py`

The script simulates MCP discovery + tool/resource access with local Python objects (no external services).

## Common mistakes and pitfalls

- **Trusting tool output as instructions**: prompt injection risk.
- **Installing unknown servers**: supply-chain risk.
- **No tool allowlist**: broad access.
- **No timeouts**: hung server blocks agent.
- **No logging**: hard to audit actions.

## Practice

1. 🟢 Define MCP server and resource.
2. 🟡 Why should tool output be treated as data, not instructions?
3. 🔴 Design a local MCP server with three safe tools and permission levels.

## Recap

- MCP standardizes how AI apps access tools/resources/prompts.
- Discovery and capability negotiation are core.
- Hosts must enforce trust boundaries and allowlists.

### Self-check questions

1. What is an MCP host?
2. What does discovery do?
3. Why vet MCP servers?

## Further reading

- MCP specification: https://modelcontextprotocol.io/specification/
- MCP Python SDK: https://github.com/modelcontextprotocol/python-sdk
- Anthropic MCP announcement: https://www.anthropic.com/news/model-context-protocol
