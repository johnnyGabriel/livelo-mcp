from crewai import Agent, Task, Crew
from crewai_tools import MCPServerAdapter
from mcp import StdioServerParameters
import os


# Create a StdioServerParameters object for the physics server
server_params=StdioServerParameters(
    command="python3", 
    args=["server.py"],
    env={"UV_PYTHON": "3.13", **os.environ},
)

# server_params = {
#     "url": "http://localhost:8080/sse",
#     "transport": "sse"
# }

# Use the StdioServerParameters object to create a MCPServerAdapter
with MCPServerAdapter(server_params) as tools:
    print(f"Available tools: {[tool for tool in tools]}")

    agent = Agent(
        role="You're a question solver about Livelo partners",
        goal="Answer anything related to Livelo partners",
        backstory="You should answer questions made about Livelo partners using information from Livelo tools",
        tools=tools,
        verbose=True,
    )

    task = Task(
        description="Qual a melhor recompensa oferecida pela Livelo?",
        expected_output="An answer for what is being asked using related tools",
        agent=agent,
    )

    crew = Crew(
        agents=[agent],
        tasks=[task],
        verbose=True,
    )

    result = crew.kickoff()

    print(result)