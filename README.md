# Deep Researcher

Deep Researcher is a multi-agent research assistant built with DeepAgents and Tavily search.

It coordinates specialized subagents to:

- plan a research strategy,
- gather evidence from web search,
- synthesize findings into a final markdown report with inline citations.

## Project Structure

- deep_researcher.py: Main orchestration script

## How It Works

The system defines:

- planner-agent: Breaks a research request into strategic search queries and a report outline.
- researcher-agent: Executes search queries and returns concise synthesized findings.
- orchestrator: Delegates work, checks for knowledge gaps, and writes the final report.

## Prerequisites

- Python 3.10+
- A Tavily API key
- Model provider credentials used by your DeepAgents setup

## Installation

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies.

Example (PowerShell):

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install python-dotenv deepagents langchain-tavily
```

## Environment Variables

Create a .env file in the project root.

```env
TAVILY_API_KEY=your_tavily_api_key
# Add your LLM provider keys as needed by DeepAgents/OpenAI
# Example:
# OPENAI_API_KEY=your_openai_api_key
```

## Run

```powershell
python deep_researcher.py
```

By default, the script runs this query:

Research the latest advancements in agentic search and Model Context Protocol (MCP).

## Customize the Query

Edit the user_query value in deep_researcher.py.

## Current Model

The orchestrator is configured with:

- openai:gpt-4o

You can change the model in deep_researcher.py in the create_deep_agent call.
