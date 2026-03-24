"""Tool Registry"""

from typing import Dict, Type
from .tools.base import ToolBase


class ToolRegistry:
    """Registry for managing tools."""

    def __init__(self):
        self._tools: Dict[str, Type[ToolBase]] = {}

    def register(self, tool_class: Type[ToolBase]):
        """Register a tool class."""
        self._tools[tool_class().name] = tool_class

    def get_tool(self, name: str) -> ToolBase:
        """Get an instance of a tool by name."""
        if name not in self._tools:
            raise ValueError(f"Tool '{name}' not registered.")
        return self._tools[name]()

    def list_tools(self) -> Dict[str, str]:
        """List all registered tools with descriptions."""
        return {name: tool_class().description for name, tool_class in self._tools.items()}


# Global registry instance
registry = ToolRegistry()