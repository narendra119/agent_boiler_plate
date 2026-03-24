"""Base Tool Class"""

from abc import ABC, abstractmethod
from typing import Any, Dict


class ToolBase(ABC):
    """Abstract base class for all tools."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Tool name."""
        pass

    @property
    @abstractmethod
    def description(self) -> str:
        """Tool description."""
        pass

    @abstractmethod
    def validate(self, args: Dict[str, Any]) -> bool:
        """Validate input arguments."""
        pass

    @abstractmethod
    def run(self, args: Dict[str, Any]) -> Any:
        """Execute the tool with given arguments."""
        pass