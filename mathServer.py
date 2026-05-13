from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Math Server")

@mcp.tool()
def add(a: int, b: int) -> int:
    """_summary_
    Add two integers
    """
    return a+b

@mcp.tool()
def multiply(a: int, b: int) -> int:
    """_summary_
    Multiply two integers
    """
    return a*b

@mcp.tool()
def divide(a: int, b: int) -> float:
    """_summary_
    Divide two integers
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a/b

@mcp.tool()
def subtract(a: int, b: int) -> int:    
    """_summary_
    Subtract two integers
    """
    return a-b

#The transport = "stdio" means that the server will communicate with the client using
#standard input and output. This is a common way to run a server in a command-line 
#environment, allowing it to receive requests and send responses through the console.

if __name__ == "__main__":
    mcp.run(transport = "stdio")