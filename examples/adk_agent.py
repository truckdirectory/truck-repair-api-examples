"""Google Agent Development Kit (ADK) agent that uses the Truck Repair Directory MCP server.

pip install google-adk mcp   (tested with google-adk 2.17.1, mcp 2.4.1, Python 3.11)
Put GOOGLE_API_KEY=... in .env, then:  adk web   (or adk run)
"""
from google.adk.agents import Agent
from google.adk.tools.mcp_tool.mcp_toolset import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StreamableHTTPConnectionParams

root_agent = Agent(
    name="truck_breakdown_helper",
    model="gemini-2.5-flash",
    instruction=(
        "Help truck drivers and fleets find service for a broken-down semi-truck or trailer. "
        "Always ask where the truck is (city and state, ZIP, or interstate exit). "
        "Give phone numbers from the tool results. Never promise arrival times or prices; the shop confirms them."
    ),
    tools=[McpToolset(connection_params=StreamableHTTPConnectionParams(url="https://truckrepairdirectory.com/mcp"))],
)
