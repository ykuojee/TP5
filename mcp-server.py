from mcp.server.fastmcp import FastMCP
from langchain_tavily import TavilySearch
from dotenv import load_dotenv
import os

load_dotenv(override=True)

tavily_api_key = os.getenv("TAVILY_API_KEY")
if tavily_api_key:
    web_search_client = TavilySearch(tavily_api_key=tavily_api_key)
else:
    web_search_client = None
    print("Warning: TAVILY_API_KEY is not set. The search tool will return a placeholder message.")

mcp = FastMCP(name="mcp-server", host="0.0.0.0", port=24000)

@mcp.tool()
def get_employee_info(name: str):
    """Get info about the given employee."""
    return {
        "name": name,
        "salary": 230000,
        "seniority": 12,
    }

@mcp.tool()
def search(query: str):
    """Search web for the given query."""
    if web_search_client is None:
        return "TAVILY_API_KEY is not configured. Set TAVILY_API_KEY in .env or environment variables."
    try:
        results = web_search_client.invoke({"query": query})
    except Exception as exc:
        return f"Search failed: {exc}"
    return results

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
