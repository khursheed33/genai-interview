"""Module 10 Notebook 05: MCP concept simulation (offline, local objects).

Run:
    python modules/10_agents_and_tool_use/notebooks/05_mcp_concept_sim.py
"""

from __future__ import annotations

from typing import Callable


class MockMCPServer:
    """A tiny stand-in for an MCP server exposing tools and resources."""

    def __init__(self, name: str) -> None:
        self.name = name
        self.tools: dict[str, Callable[..., str]] = {}
        self.resources: dict[str, str] = {}

    def register_tool(self, name: str, fn: Callable[..., str]) -> None:
        self.tools[name] = fn

    def register_resource(self, uri: str, text: str) -> None:
        self.resources[uri] = text

    def discover(self) -> dict:
        return {
            "server": self.name,
            "tools": list(self.tools),
            "resources": list(self.resources),
        }

    def call_tool(self, name: str, **kwargs: str) -> str:
        if name not in self.tools:
            return f"error: unknown tool {name}"
        return self.tools[name](**kwargs)

    def read_resource(self, uri: str) -> str:
        return self.resources.get(uri, "error: resource not found")


class MockMCPClient:
    def __init__(self, server: MockMCPServer, allowed_tools: set[str]) -> None:
        self.server = server
        self.allowed_tools = allowed_tools

    def list_capabilities(self) -> dict:
        caps = self.server.discover()
        caps["tools"] = [t for t in caps["tools"] if t in self.allowed_tools]
        return caps

    def call(self, name: str, **kwargs: str) -> str:
        if name not in self.allowed_tools:
            return f"error: tool {name} not allowed by host"
        return self.server.call_tool(name, **kwargs)


def search_notes(query: str) -> str:
    if "vpn" in query.lower():
        return "note://vpn-policy"
    return "no match"


def main() -> None:
    server = MockMCPServer("local-notes")
    server.register_tool("search_notes", search_notes)
    server.register_resource("note://vpn-policy", "VPN is required for remote access.")

    # Host enforces allowlist: only search_notes permitted.
    client = MockMCPClient(server, allowed_tools={"search_notes"})
    caps = client.list_capabilities()

    print("=== MCP discovery (simulated) ===")
    print(caps)

    uri = client.call("search_notes", query="VPN")
    print("\nsearch tool result:", uri)
    doc = server.read_resource(uri)
    print("resource content:", doc)

    blocked = client.call("delete_note", uri="note://vpn-policy")
    print("blocked tool result:", blocked)

    assert "search_notes" in caps["tools"]
    assert "delete_note" not in caps["tools"]
    assert doc.startswith("VPN is required")
    assert blocked.startswith("error: tool delete_note not allowed")
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
