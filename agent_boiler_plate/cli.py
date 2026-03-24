"""CLI for Agent"""

import sys
import os
from dotenv import load_dotenv
from .agent import Agent

# Load environment variables from .env
load_dotenv()


def main():
    if len(sys.argv) < 2:
        print("Usage: agent 'your query' [--provider openai|grok|claude]")
        return
    query = sys.argv[1]
    provider = "openai"
    api_key = None
    i = 2
    while i < len(sys.argv):
        if sys.argv[i] == "--provider":
            provider = sys.argv[i+1]
            i += 2
        else:
            i += 1
    
    # Get API key from env based on provider
    if provider == "openai":
        api_key = os.getenv("OPENAI_API_KEY")
    elif provider == "grok":
        api_key = os.getenv("GROK_API_KEY")
    elif provider == "claude":
        api_key = os.getenv("ANTHROPIC_API_KEY")
    
    if not api_key:
        print(f"API key not found for {provider}. Set the appropriate environment variable or use .env file.")
        return
    
    agent = Agent(llm_provider=provider, api_key=api_key)
    response = agent.run(query)
    print(response)


if __name__ == "__main__":
    main()