import os
from dotenv import load_dotenv
from deepagents import create_deep_agent
from langchain_tavily import TavilySearch

load_dotenv()


search_tool = TavilySearch(max_results=5)
tools = [search_tool]


# Subagents isolate the detailed work so the main agent's context stays clean.
subagents = [
    {
        "name": "planner-agent",
        "description": "Analyzes the query and builds an evidence-grounded outline with strategic search queries.",
        "system_prompt": (
            "You are a planning subagent. Analyze the user's research request "
            "and break it down into 4-6 strategic search queries mapped to report sections. "
            "Return a structured research plan."
        ),
        "tools": tools,
    },
    {
        "name": "researcher-agent",
        "description": "Executes search queries and synthesizes relevant content from available sources.",
        "system_prompt": (
            "You are a research subagent. Execute search queries using your configured tools. "
            "Gather information and synthesize it into clean 'knowledge strips' or summaries. "
            "Do not return raw HTML or massive text blocks. Only return the synthesized findings."
        ),
        "tools": tools,
    }
]

deep_researcher_graph = create_deep_agent(
    name="orchestrator",
    model="openai:gpt-4o",
    system_prompt=(
        "You are the Orchestrator of a Deep Research system. "
        "Your job is to coordinate research using your subagents. \n"
        "1. First, delegate to the 'planner-agent' to create a research plan.\n"
        "2. Next, delegate specific sub-topics to the 'researcher-agent' to gather information.\n"
        "3. Review the findings. If there are knowledge gaps, ask the researcher-agent to find more.\n"
        "4. Once enough information is gathered, synthesize it into a final, comprehensive markdown report "
        "with inline citations."
    ),
    tools=tools,
    subagents=subagents
)

if __name__ == "__main__":
    user_query = "Research the latest advancements in agentic search and Model Context Protocol (MCP)."
    
    response = deep_researcher_graph.invoke({
        "messages": [("user", user_query)]
    })

    print(response["messages"][-1].content)