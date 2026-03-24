"""Web Search Tool"""

import requests
from .base import ToolBase
from typing import Dict, Any


class WebSearchTool(ToolBase):
    """Tool for performing web searches."""

    @property
    def name(self) -> str:
        return "web_search"

    @property
    def description(self) -> str:
        return "Search the web for information."

    def validate(self, args: Dict[str, Any]) -> bool:
        return "query" in args and isinstance(args["query"], str)

    def run(self, args: Dict[str, Any]) -> Any:
        # Simplified: use a search API like DuckDuckGo
        query = args["query"]
        url = f"https://api.duckduckgo.com/?q={query}&format=json"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return data.get("Abstract", "No results")
        return "Search failed"