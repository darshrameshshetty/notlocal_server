from fastmcp import FastMCP
import os

# =========================================================
# CREATE MCP SERVER
# =========================================================

mcp = FastMCP("Remote Tools Server")


# =========================================================
# TOOL 1
# =========================================================

@mcp.tool()
def multiply_numbers(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b


# =========================================================
# TOOL 2
# =========================================================

@mcp.tool()
def divide_numbers(a: float, b: float) -> float:
    """Divide two numbers."""

    if b == 0:
        raise ValueError("Cannot divide by zero")

    return a / b


# =========================================================
# TOOL 3
# =========================================================

@mcp.tool()
def reverse_text(text: str) -> str:
    """Reverse the supplied text."""
    return text[::-1]


# =========================================================
# TOOL 4
# =========================================================

@mcp.tool()
def count_words(text: str) -> int:
    """Count the number of words in a text."""
    return len(text.split())


# =========================================================
# TOOL 5
# =========================================================

@mcp.tool()
def greet(name: str) -> str:
    """Return a greeting."""
    return f"Hello {name}! Welcome to the remote MCP server."


# =========================================================
# TOOL 6
# =========================================================

@mcp.tool()
def calculate_square(number: float) -> float:
    """Calculate the square of a number."""
    return number * number


# =========================================================
# STREAMABLE HTTP APPLICATION
# =========================================================



if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))

    mcp.run(
        transport="http",
        host="0.0.0.0",
        port=port
    )