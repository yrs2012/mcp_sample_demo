#
# import subprocess
# import sys
# import json
# import time
#
# def call_mcp_date_service():
#     """调用MCP日期服务获取当前时间"""
#     # 启动服务进程
#     process = subprocess.Popen(
#         [sys.executable, 'mcp_date_server.py'],
#         stdin=subprocess.PIPE,
#         stdout=subprocess.PIPE,
#         stderr=subprocess.PIPE,
#         text=True
#     )
#     print("Wait server start.")
#     time.sleep(3)
#
#     try:
#         # 1. 初始化连接 - 客户端启动后，主动与 MCP Server 建立通信
#         init_msg = {"method": "initialize", "params": {}}
#         process.stdin.write(json.dumps(init_msg) + "\n")
#         process.stdin.flush()
#
#         # 读取响应
#         response = process.stdout.readline()
#         print("1. 初始化响应:", response.strip())
#
#         # 2. 获取工具列表 - 客户端向 Server 请求可用工具清单
#         list_tools_msg = {"method": "tools/list"}
#         process.stdin.write(json.dumps(list_tools_msg) + "\n")
#         process.stdin.flush()
#
#         tools_response = process.stdout.readline()
#         print("2. 工具列表:", tools_response.strip())
#
#         # 3. 用户发起请求 - 模拟用户输入自然语言问题
#         user_request = "请告诉我现在的时间"
#         print(f"3. 用户发起请求: {user_request}")
#
#         # 4. 模型解析需求 - 模拟LLM判断需要调用工具
#         print("4. 模型解析需求: 确定需要调用 get_current_datetime 工具")
#
#         # 5. 请求用户授权 - 模拟用户确认后才执行(此处简化为直接执行)
#         print("5. 请求用户授权: 用户已授权执行")
#
#         # 6. 执行工具调用 - 客户端发送调用指令 → Server 执行操作 → 返回结果
#         tool_call_msg = {
#             "method": "tools/call",
#             "params": {
#                 "name": "get_current_datetime",
#                 "arguments": {}
#             }
#         }
#         process.stdin.write(json.dumps(tool_call_msg) + "\n")
#         process.stdin.flush()
#
#         result = process.stdout.readline()
#         print("6. 调用结果:", result.strip())
#
#         # 7. 生成最终响应 - 模型整合工具返回的数据，生成自然语言回答
#         print("7. 生成最终响应: 当前系统时间是 " + json.loads(result)["result"])
#
#     finally:
#         process.terminate()
#
# if __name__ == "__main__":
#     call_mcp_date_service()
