"""Logging Module"""

import logging
import json
from typing import Any, Dict


class AgentLogger:
    """Custom logger for agent events."""

    def __init__(self, name: str = "agent"):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.INFO)
        handler = logging.StreamHandler()
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)
        self.logger.addHandler(handler)

    def log_event(self, event: str, data: Dict[str, Any]):
        """Log a structured event."""
        message = json.dumps({"event": event, **data})
        self.logger.info(message)

    def log_error(self, error: str, data: Dict[str, Any] = None):
        """Log an error."""
        if data is None:
            data = {}
        self.log_event("error", {"error": error, **data})


# Global logger instance
logger = AgentLogger()