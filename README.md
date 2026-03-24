# agent_boiler_plate

BoilerPlate Code to build a full-blown agent

## Overview

This project provides a generic boilerplate for building autonomous agents. It includes a modular toolset, custom agentic loop, memory management, and LLM abstraction without relying on heavy frameworks like LangChain. Use UV for package management.

## Functional Requirements

### Core Agent Loop
- The agent shall process user inputs and generate responses through an iterative decision-making loop.
- The loop shall include: input processing, action planning, tool selection, execution, observation, memory update, and termination checks.
- The agent shall support configurable max steps to prevent infinite loops.
- The agent shall handle errors gracefully, logging failures and attempting retries where appropriate.

### Toolset
- The agent shall support a registry of tools, each implemented as a class with methods for validation, execution, and description.
- Tools shall be modular, with one file per tool in the `agent_boiler_plate/tools/` package.
- Required tools:
  - Web Search Tool: Perform web searches and return results.
  - Code Execution Tool: Safely execute code snippets in a sandboxed environment.
  - Terminal Tool: Run shell commands with allowlisted operations for security.
  - HTTP API Tool: Make generic REST API calls with authentication, retries, and timeouts.
  - Vector DB (Qdrant) Tool: Store and query vector embeddings for semantic search.
  - SQL DB (Postgres) Tool: Execute SQL queries on PostgreSQL databases.
- Each tool shall validate inputs and return structured outputs.
- Tools shall be dynamically registerable and discoverable.

### Memory and State
- Memory shall store conversation history, tool outputs, and context for retrieval.
- Memory shall provide methods to append entries (user input, agent decisions, tool results) and query recent history.
- State shall track agent run progress, including step count, finish conditions, and metrics (e.g., latency, token usage).
- Memory and state shall be separate: memory for content, state for control.
- Memory shall support in-memory storage for MVP and optional disk-based persistence.

### LLM Abstraction
- The agent shall use a lightweight LLM abstraction supporting multiple providers (OpenAI, Grok, Claude).
- The abstraction shall handle prompts, parameters, and responses uniformly.
- Supported providers: OpenAI (default), Grok (xAI), Claude (Anthropic).
- API keys can be passed via environment variables or CLI.

### Persistence
- For MVP, use in-memory persistence for memory.
- For production, support disk-based persistence using SQL (SQLite/PostgreSQL) for structured data.
- Optionally integrate RAG with vector DB (Qdrant) for semantic retrieval in large conversation datasets.
- Vector DB shall scale for millions of conversations/users via sharding, indexing, and cloud hosting.

### Security and Safety
- Tools like Code Execution and Terminal shall use allowlists and sandboxing to prevent malicious operations.
- External API calls shall include rate limiting and authentication.
- The agent shall log all actions for auditability.

### Testing and Documentation
- The boilerplate shall include unit tests for tools, memory, and agent loop.
- README shall provide usage examples, installation instructions, and guidelines for adding new tools.
- Code shall be modular and extensible for custom agent builds.

## Architecture

- **Package Structure**:
  - `agent_boiler_plate/agent.py`: Core agent loop.
  - `agent_boiler_plate/toolkit.py`: Tool registry.
  - `agent_boiler_plate/memory.py`: Memory and state management.
  - `agent_boiler_plate/logging.py`: Event logging.
  - `agent_boiler_plate/llm/`: LLM abstraction and adapters.
  - `agent_boiler_plate/tools/`: Individual tool implementations.

- **Dependencies**: Managed with UV; include `python-llm`, `requests`, `qdrant-client`, `psycopg2`, etc.

## Implementation Plan

1. Initialize with UV: Create `pyproject.toml`, `requirements.txt`, and basic package structure.
2. Implement tool base and registry.
3. Build core tools (web search, code execution, terminal, HTTP API, Qdrant, Postgres).
4. Add LLM abstraction with adapters.
5. Develop agent loop with memory and state integration.
6. Add persistence options (SQL for MVP, RAG for advanced).
7. Write tests and update documentation.
8. Provide examples and CLI for quick starts.

## Installation

```bash
uv sync
cp .env.example .env
# Edit .env with your API keys
```

## Usage

```bash
# Copy and edit .env file
cp .env.example .env
# Add your API keys to .env

# Run with default OpenAI
uv run agent "Search for Python tutorials"

# Run with Grok
uv run agent "Search for Python tutorials" --provider grok

# Run with Claude
uv run agent "Search for Python tutorials" --provider claude
```

## Contributing

Add new tools by subclassing `ToolBase` and registering in `toolkit.py`. Follow the functional requirements for consistency.
