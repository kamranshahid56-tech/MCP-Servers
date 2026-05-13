from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage
from dotenv import load_dotenv
import asyncio
import warnings
warnings.filterwarnings("ignore")

load_dotenv()

async def main():
    client = MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": ["mathServer.py"],
                "transport": "stdio"
            },
            "weather": {
                "transport": "streamable-http",
                "url": "http://127.0.0.1:8000/mcp"
            }
        }
    )

    tools = await client.get_tools()
    print("Available tools:", [t.name for t in tools])

    # Make a dict for easy tool lookup
    tools_by_name = {tool.name: tool for tool in tools}
    print("Tools dict keys:", list(tools_by_name.keys()))

    model = ChatGroq(model="llama-3.3-70b-versatile").bind_tools(tools)

    async def call_with_tools(user_message: str):
        messages = [HumanMessage(content=user_message)]

        # Step 1: LLM decides which tool to call
        response = await model.ainvoke(messages)
        messages.append(response)

        print(f"\nQuery: {user_message}")
        print(f"Tool calls made: {[tc['name'] for tc in response.tool_calls] if response.tool_calls else 'None'}")

        # Step 2: Execute every tool the LLM requested
        if response.tool_calls:
            for tool_call in response.tool_calls:
                tool_name = tool_call["name"]
                tool_args = tool_call["args"]

                print(f"Calling tool: {tool_name} with args: {tool_args}")

                # Actually invoke the MCP tool
                tool_result = await tools_by_name[tool_name].ainvoke(tool_args)

                # Add result back to message history
                messages.append(ToolMessage(
                    content=str(tool_result),
                    tool_call_id=tool_call["id"]
                ))

            # Step 3: LLM generates final answer using tool result
            final_response = await model.ainvoke(messages)
            return final_response.content
        else:
            return response.content

    # Math
    math_result = await call_with_tools("What is (3*5) + 2?")
    print(f"Math Response: {math_result}")

    # Weather
    weather_result = await call_with_tools("What is the weather in London?")
    print(f"Weather Response: {weather_result}")

asyncio.run(main())