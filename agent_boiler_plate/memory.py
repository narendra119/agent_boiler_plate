"""Memory and State Management"""

from typing import List, Dict, Any
from dataclasses import dataclass


@dataclass
class MemoryEntry:
    """A single entry in memory."""
    type: str  # 'user', 'agent', 'tool'
    content: Any
    timestamp: float


class Memory:
    """Handles conversation and tool history."""

    def __init__(self):
        self.history: List[MemoryEntry] = []

    def add_user_input(self, text: str):
        """Add user input to memory."""
        import time
        self.history.append(MemoryEntry('user', text, time.time()))

    def add_agent_decision(self, decision: str):
        """Add agent decision to memory."""
        import time
        self.history.append(MemoryEntry('agent', decision, time.time()))

    def add_tool_output(self, tool_name: str, output: Any):
        """Add tool output to memory."""
        import time
        self.history.append(MemoryEntry('tool', {'tool': tool_name, 'output': output}, time.time()))

    def get_recent_history(self, n: int = 20) -> List[MemoryEntry]:
        """Get the last n entries."""
        return self.history[-n:]


@dataclass
class AgentState:
    """Tracks agent run state."""
    step_count: int = 0
    max_steps: int = 100
    is_finished: bool = False
    last_tool: str = ""
    metrics: Dict[str, Any] = None

    def __post_init__(self):
        if self.metrics is None:
            self.metrics = {}