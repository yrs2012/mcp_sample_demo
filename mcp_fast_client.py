# -*- coding: utf-8 -*-

import asyncio

# https://gofastmcp.com/clients/client
from fastmcp import Client, FastMCP

import subprocess
import sys
import time

# process = subprocess.Popen(
#         [sys.executable, '.\.venv\Scripts\python.exe', 'mcp_date_server.py'],
#         stdin=subprocess.PIPE,
#         stdout=subprocess.PIPE,
#         stderr=subprocess.PIPE,
#         text=True
#     )
# print(process)
# print("Wait server start.")
# time.sleep(3)

# In-memory server (ideal for testing)
server = FastMCP("TestServer")
client = Client(server)

# HTTP server
client = Client("http://127.0.0.1:8000/mcp")

# Local Python script
# client = Client("mcp_fast_server.py") // error

async def main():
    async with client:
        # Basic server interaction
        await client.ping()

        # List available operations
        tools = await client.list_tools()
        resources = await client.list_resources()
        prompts = await client.list_prompts()
        print("tools:", tools)
        print("resources:", resources)
        print("prompts:", prompts)

        print("-" * 50)
        # Execute operations
        result = await client.call_tool("add", {"a": 1, "b": 2})
        print("Add call result:", result)

        print("-" * 50)
        # Resources use prefixed URIs
        # icons = await client.read_resource("weather://weather/icons/sunny")

        print("-" * 50)
        prompt = await client.get_prompt("greet_user", {"name": "greet_user", "style" : "formal"})
        print("Prompt:", prompt)

asyncio.run(main())