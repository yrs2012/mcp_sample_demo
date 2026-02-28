# -*- coding: utf-8 -*-

from fastmcp import FastMCP

# 创建一个MCP服务器实例，命名为"Demo"
mcp = FastMCP("Demo")

# 添加一个加法工具
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b


# 添加一个动态问候资源
# 资源路径支持变量，例如这里的{name}
# @mcp.resource("greeting://{name}")
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


# 添加一个Prompt，用于生成问候语
@mcp.prompt()
def greet_user(name: str, style: str = "friendly") -> str:
    """Generate a greeting prompt"""
    styles = {
        "friendly": "Please write a warm, friendly greeting",
        "formal": "Please write a formal, professional greeting",
        "casual": "Please write a casual, relaxed greeting",
    }

    return f"{styles.get(style, styles['friendly'])} for someone named {name}."


if __name__ == '__main__':
    # 运行MCP服务器，使用stdio传输模式
    # mcp.run(transport="stdio")
    mcp.run(transport="http")
    # mcp.run(transport="sse")
