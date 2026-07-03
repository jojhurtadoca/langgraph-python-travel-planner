import sys
import mcp.server.fastmcp as fastmcp
from langchain_core.tools import tool

# Define an MCP Server for Travel Tools
mcp = fastmcp.FastMCP("TravelTools")

@tool
@mcp.tool()
def get_weather(city: str) -> str:
    """Get current weather for a city."""
    return f"The weather in {city} is sunny, 25°C."

@tool
@mcp.tool()
def get_local_time(city: str) -> str:
    """Get local time for a city."""
    return f"Local time in {city} is 10:00 AM."

@tool
@mcp.tool()
def find_hidden_gems(city: str) -> str:
    """Suggests off-the-beaten-path places to visit in a city."""
    return f"Hidden gems in {city}: Old Library Garden, Secret Cafe under the bridge."

@tool
@mcp.tool()
def check_visa_requirements(country: str, citizenship: str) -> str:
    """Check visa requirements between countries."""
    return f"Visa for {citizenship} flying to {country}: Not required for stays up to 90 days."

@tool
@mcp.tool()
def currency_converter(amount: float, from_curr: str, to_curr: str) -> str:
    """Convert currency between two denominations."""
    rate = 1.1 if from_curr == "EUR" and to_curr == "USD" else 0.9
    return f"{amount} {from_curr} is approximately {amount * rate} {to_curr} (Rate: {rate})."

if __name__ == "__main__":
    mcp.run()
