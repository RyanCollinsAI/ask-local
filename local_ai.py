# /// script
# dependencies = ["mcp", "httpx"]
# ///
# One tool for Claude Code: send an easy job to the free local model in Ollama.
import httpx
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("local-ai")


@mcp.tool()
def ask_local(prompt: str) -> str:
    """Run an easy job (summarize, rewrite, draft, classify) on the free local model. Costs no Claude usage."""
    r = httpx.post("http://127.0.0.1:11434/api/chat", timeout=600, json={
        "model": "qwen3.5:9b", "stream": False, "think": False,
        "messages": [{"role": "user", "content": prompt}],
    })
    r.raise_for_status()
    return r.json()["message"]["content"]


mcp.run()
