"""Core Agent Loop"""

from .memory import Memory, AgentState
from .toolkit import registry
from .llm.adapter import get_llm_adapter
from .logging import logger
from typing import Dict, Any


class Agent:
    """Main agent class."""

    def __init__(self, llm_provider: str = "openai", **llm_config):
        self.memory = Memory()
        self.state = AgentState()
        self.llm = get_llm_adapter(llm_provider, **llm_config)

    def run(self, user_input: str) -> str:
        """Run the agent loop."""
        self.memory.add_user_input(user_input)
        logger.log_event("start_run", {"input": user_input})

        while not self.state.is_finished and self.state.step_count < self.state.max_steps:
            self.state.step_count += 1

            # Get context
            history = self.memory.get_recent_history(10)
            context = "\n".join([f"{entry.type}: {entry.content}" for entry in history])

            # Decide action
            prompt = f"Context:\n{context}\n\nDecide next action. Available tools: {list(registry.list_tools().keys())}"
            decision = self.llm.generate(prompt)
            self.memory.add_agent_decision(decision)
            logger.log_event("decision", {"step": self.state.step_count, "decision": decision})

            # Parse decision (simplified: assume format "TOOL: args")
            if "TOOL:" in decision:
                tool_name, args_str = decision.split("TOOL:")[1].strip().split(" ", 1)
                args = eval(args_str)  # Simple eval, in practice use JSON
                tool = registry.get_tool(tool_name)
                if tool.validate(args):
                    output = tool.run(args)
                    self.memory.add_tool_output(tool_name, output)
                    self.state.last_tool = tool_name
                    logger.log_event("tool_run", {"tool": tool_name, "output": output})
                else:
                    logger.log_error("Invalid tool args", {"tool": tool_name, "args": args})
            else:
                # Assume response
                self.state.is_finished = True
                return decision

        return "Max steps reached or finished."