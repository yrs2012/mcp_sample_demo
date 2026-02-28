#
# import json
# import asyncio
# from datetime import datetime
# from typing import Any, Dict, List
# # from modelcontextprotocol import ServerCapabilities, Tool, Implementation
# # from modelcontextprotocol import Implementation
# from modelcontextprotocol.server import Server
#
# # 初始化MCP服务器
# server = Server(
#     Implementation(
#         name="date-server",
#         version="1.0.0"
#     )
#     # ,
#     # ServerCapabilities(
#     #     tools=True
#     # )
# )
#
# # 注册获取当前日期时间的工具
# @server.tool()
# async def get_current_datetime() -> str:
#     """获取当前系统日期和时间"""
#     return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#
# if __name__ == "__main__":
#     # 启动MCP服务(默认监听stdin/stdout)
#     server.run()
