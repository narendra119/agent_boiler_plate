"""LLM Adapter using OpenAI, Grok, or Claude"""

from openai import OpenAI
from anthropic import Anthropic
from typing import Dict, Any


class LLMAdapter:
    """Adapter for LLM calls."""

    def __init__(self, provider: str, api_key: str = None, model: str = None):
        self.provider = provider
        if provider == "openai":
            self.client = OpenAI(api_key=api_key)
            self.model = model or "gpt-3.5-turbo"
        elif provider == "grok":
            self.client = OpenAI(api_key=api_key, base_url="https://api.x.ai/v1")
            self.model = model or "grok-beta"
        elif provider == "claude":
            self.client = Anthropic(api_key=api_key)
            self.model = model or "claude-3-sonnet-20240229"
        else:
            raise ValueError(f"Unsupported provider: {provider}")

    def generate(self, prompt: str, **kwargs) -> str:
        """Generate response from LLM."""
        if self.provider in ["openai", "grok"]:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                **kwargs
            )
            return response.choices[0].message.content
        elif self.provider == "claude":
            response = self.client.messages.create(
                model=self.model,
                max_tokens=kwargs.get("max_tokens", 1000),
                messages=[{"role": "user", "content": prompt}]
            )
            return response.content[0].text


# Factory for adapters
def get_llm_adapter(provider: str = "openai", **config) -> LLMAdapter:
    """Get LLM adapter by provider."""
    return LLMAdapter(provider, **config)