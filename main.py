from fastmcp import FastMCP

mcp = FastMCP(name="test-fast-mcp", version="0.1.0")

@mcp.tool
def add(a: int, b: int) -> int:
    """Add two integers together.
    
    Args:
        a: First integer
        b: Second integer
        
    Returns:
        The sum of a and b
    """
    return a + b

@mcp.tool
def subtract(a: int, b: int) -> int:
    """Subtract the second integer from the first.
    
    Args:
        a: First integer
        b: Second integer
        
    Returns:
        The difference of a and b
    """
    return a - b

@mcp.tool
def multiply(a: int, b: int) -> int:
    """Multiply two integers together.
    
    Args:
        a: First integer
        b: Second integer
        
    Returns:
        The product of a and b
    """
    return a * b

@mcp.tool
def divide(a: int, b: int) -> float:
    """Divide the first integer by the second.
    
    Args:
        a: First integer (dividend)
        b: Second integer (divisor)
        
    Returns:
        The quotient of a divided by b
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def main():
    print("Starting MCP server with tools:")
    print("- add(a: int, b: int) -> int")
    print("- subtract(a: int, b: int) -> int")
    print("- multiply(a: int, b: int) -> int")
    print("- divide(a: int, b: int) -> float")
    mcp.run()

if __name__ == "__main__":
    main()
