from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather Server")

@mcp.tool()
async def get_weather(location: str) -> str:
    """_summary_
    Get the current weather for a given location
    """
    # Here you would implement the logic to get the weather for the given location
    # For demonstration purposes, we'll return a dummy weather report
    return f"The current weather in {location} is sunny with a temperature of 25°C."    

#The transport = "streamable-http" means that the server will communicate with the client using
#HTTP protocol, allowing it to receive requests and send responses over the web. This is a

if __name__ == "__main__":
    mcp.run(transport = "streamable-http")

