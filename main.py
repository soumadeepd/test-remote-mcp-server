from fastmcp import FastMCP
import random
import json

# Create MCP server instance
mcp = FastMCP("Simple Calculator Server")

# Tool: Add two numbers
@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers together.

    Args:
        a (int): First number
        b (int): Second number
    
    Returns:
        int: Sum of the two numbers
    """
    return a + b

@mcp.tool
def random_number(min_value: int = 1, max_value: int = 100) -> int:
    """Generate a random number between a range.

    Args:
        min_value (int): Minimum value of the range
        max_value (int): Maximum value of the range
    
    Returns:
        int: Random number between min_value and max_value
    """
    return random.randint(min_value, max_value)

@mcp.resource("info://server")
def server_info()-> str:
    """Get information about this server."""
    info = {
        "name": "Simple Calculator Server",
        "version": "1.0.0",
        "description": "A MCP server with math tools.",
        "tools": ["add", "random_number"],
        "author": "Sam",
        "license": "MIT"
    }
    return json.dumps(info, indent=2)

# Start the server
if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)