import random
from fastmcp import FastMCP

# Create a FastMCP server instance
mcp = FastMCP(name="Demo Server")

# Define the tools
@mcp.tool
def roll_dice(n_dice: int = 1) -> list[int]:
  """Roll n_dice 6-sided dice and return results."""
  return [random.randint(1, 6) for _ in range(n_dice)]

@mcp.tool
def add_numbers(a: float, b: float) -> float:
  """Add two numbers together and return sum."""
  return a+b

# Run server
if __name__ == "__main__":
  mcp.run()
