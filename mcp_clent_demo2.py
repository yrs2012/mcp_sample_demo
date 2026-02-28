# import json
# import requests
# from typing import Dict, Any, List
#
#
# class MCPClient:
#     def __init__(self, base_url: str = "http://localhost:8000"):
#         self.base_url = base_url.rstrip('/')
#         self.tools_list = []
#         self.resources_list = []
#         self.prompts_list = []
#
#     def initialize(self) -> bool:
#         """
#         初始化MCP客户端，获取可用的服务列表
#         """
#         # try:
#         #     # 获取工具列表
#         #     tools_response = requests.get(f"{self.base_url}/mcp/tools")
#         #     if tools_response.status_code == 200:
#         #         self.tools_list = tools_response.json().get('tools', [])
#         #
#         #     # 获取资源列表
#         #     resources_response = requests.get(f"{self.base_url}/mcp/resources")
#         #     if resources_response.status_code == 200:
#         #         self.resources_list = resources_response.json().get('resources', [])
#         #
#         #     # 获取提示词模板列表
#         #     prompts_response = requests.get(f"{self.base_url}/mcp/prompts")
#         #     if prompts_response.status_code == 200:
#         #         self.prompts_list = prompts_response.json().get('prompts', [])
#         #
#         #     return True
#         # except Exception as e:
#         #     print(f"MCP初始化失败: {e}")
#         #     return False
#
#         return True
#
#     def list_tools(self) -> List[Dict[str, Any]]:
#         """获取可用工具列表"""
#         # return self.tools_list
#
#         headers = {
#             "Content-Type": "application/json",
#             "Accept": "application/json, text/event-stream",
#             "User-Agent": "MCP-Client/1.0"
#         }
#         # 构建JSON-RPC请求
#         payload = {
#             "jsonrpc": "2.0",
#             "method": "tools/list",
#             "params": {},
#             "id": 1
#         }
#
#         response1 = requests.post(f"{self.base_url}/mcp", headers=headers, json=payload)
#         print(f"状态码: {response1.status_code}")
#         print(f"响应头: {dict(response1.headers)}")
#         # 提取session ID
#         session_id = response1.headers.get('mcp-session-id')
#         print(f"获取到session ID: {session_id}")
#
#         # 第二次请求（带上session ID）
#         if session_id:
#             print("\n第二次请求（带上session ID）...")
#             headers['mcp-session-id'] = session_id  # 添加session ID到请求头
#
#         response = requests.post(f"{self.base_url}/mcp", headers=headers, json=payload)
#         print(f"状态码: {response.status_code}")
#         print(f"响应头: {response.headers}")
#         print(f"响应内容: {response.text}")
#         print("list_tools response:", response)
#         result = response.json()
#         if "result" in result:
#             tools = result["result"]["tools"]
#             for tool in tools:
#                 print(f"工具名称: {tool['name']}")
#                 print(f"描述: {tool.get('description', '无')}")
#                 print(f"输入模式: {json.dumps(tool['inputSchema'], indent=2)}")
#                 print("-" * 50)
#             return tools
#
#     def list_resources(self) -> List[Dict[str, Any]]:
#         """获取可用资源列表"""
#         return self.resources_list
#
#     def list_prompts(self) -> List[Dict[str, Any]]:
#         """获取可用提示词模板列表"""
#         return self.prompts_list
#
#     def call_tool(self, tool_name: str, params: Dict[str, Any]) -> Dict[str, Any]:
#         """调用指定工具"""
#         payload = {
#             "jsonrpc": "2.0",
#             "method": f"tools/{tool_name}",
#             "params": params,
#             "id": 1
#         }
#         try:
#             response = requests.post(f"{self.base_url}/mcp", json=payload)
#             return response.json()
#         except Exception as e:
#             return {"error": str(e)}
#
#     def get_resource(self, resource_path: str) -> Dict[str, Any]:
#         """获取指定资源"""
#         try:
#             response = requests.get(f"{self.base_url}/mcp/resources/{resource_path}")
#             return response.json()
#         except Exception as e:
#             return {"error": str(e)}
#
#     def apply_prompt(self, template_id: str, context: Dict[str, Any]) -> Dict[str, Any]:
#         """应用提示词模板"""
#         payload = {
#             "jsonrpc": "2.0",
#             "method": f"prompts/{template_id}",
#             "params": context,
#             "id": 3
#         }
#         try:
#             response = requests.post(f"{self.base_url}/mcp/prompts", json=payload)
#             return response.json()
#         except Exception as e:
#             return {"error": str(e)}
#
#
# def main():
#     print("=== MCP标准接口测试 ===")
#
#     # 初始化MCP客户端
#     client = MCPClient("http://localhost:8000")
#     # client = MCPClient("http://127.0.0.1:8000")
#     if not client.initialize():
#         print("MCP客户端初始化失败!")
#         return
#
#     # 显示可用服务列表
#     print("\n[可用工具列表]:")
#     for tool in client.list_tools():
#         print(f"  - {tool.get('name', '未知工具')}: {tool.get('description', '无描述')}")
#
#     print("\n[可用资源列表]:")
#     for resource in client.list_resources():
#         print(f"  - {resource.get('path', '未知路径')}: {resource.get('description', '无描述')}")
#
#     print("\n[可用提示词模板列表]:")
#     for prompt in client.list_prompts():
#         print(f"  - {prompt.get('id', '未知ID')}: {prompt.get('description', '无描述')}")
#
#     # 测试工具服务调用示例
#     calc_result = client.call_tool("calculator.add", {"a": 10, "b": 5})
#     print("\n[工具服务] 计算器加法结果:", calc_result)
#
#     # 测试资源服务调用示例
#     user_info = client.get_resource("users/profile/current")
#     print("[资源服务] 当前用户信息:", user_info)
#
#     # 测试提示服务调用示例
#     reply_context = {
#         "customer_name": "张三",
#         "product_name": "智能音箱"
#     }
#     prompt_result = client.apply_prompt("customer_service.reply", reply_context)
#     print("[提示服务] 客服回复模板应用结果:", prompt_result)
#
#
# if __name__ == "__main__":
#     main()


import requests
import json
import sseclient  # 需要安装：pip install sseclient-py
from typing import Dict, Any, List, Optional, Generator
import time


class MCPClient:
    """完整的MCP客户端，支持SSE和JSON-RPC"""

    def __init__(self, base_url: str = "http://127.0.0.1:8000", endpoint: str = "/mcp"):
        self.base_url = base_url
        self.endpoint = endpoint
        self.url = f"{base_url}{endpoint}"
        self.session_id = None
        self.request_id = 1
        self.initialized = False
        self.session = requests.Session()

        # 基础请求头
        self.headers = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": "MCP-Python-Client/1.0"
        }

    def _send_request(self, method: str, params: Dict = None) -> Dict:
        """发送请求并处理响应（包括SSE格式）"""
        if params is None:
            params = {}

        # 构建请求payload
        payload = {
            "jsonrpc": "2.0",
            "method": method,
            "params": params,
            "id": self.request_id
        }
        current_id = self.request_id
        self.request_id += 1

        # 准备请求头
        request_headers = self.headers.copy()
        if self.session_id:
            request_headers['mcp-session-id'] = self.session_id

        print(f"发送请求: {method} (ID: {current_id})")
        print(f"请求头: {request_headers}")
        print(f"请求体: {json.dumps(payload, indent=2)}")

        try:
            # 发送请求
            response = self.session.post(
                self.url,
                headers=request_headers,
                json=payload,
                #stream=True,  # 重要：允许流式响应
                stream=False,
                timeout=30
            )
            # print("response:", response.text)
            # print("response:", response.content)
            print(f"响应状态码: {response.status_code}")
            print(f"响应头: {dict(response.headers)}")

            # 检查并保存session ID
            if 'mcp-session-id' in response.headers:
                new_session_id = response.headers['mcp-session-id']
                if new_session_id != self.session_id:
                    print(f"更新session ID: {self.session_id} -> {new_session_id}")
                    self.session_id = new_session_id

            # 处理SSE响应
            # if response.headers.get('content-type', '').startswith('text/event-stream'):
            #     print("检测到SSE响应格式")
            #     return self._handle_sse_response(response, current_id)
            # else:
            #     # 普通JSON响应
            #     return response.json()

            result_str = response.text
            pos = result_str.find("data:")
            if pos > 0:
                result_str = result_str[pos + 5:].strip()
            return json.loads(result_str)

        except requests.exceptions.RequestException as e:
            print(f"请求异常: {e}")
            return {"error": {"code": -1, "message": str(e)}}

    def _handle_sse_response(self, response, expected_id: int) -> Dict:
        """处理Server-Sent Events响应"""
        client = sseclient.SSEClient(response)

        for event in client.events():
            print(f"收到SSE事件: {event.event}, 数据: {event.data}")

            if event.event == 'message' and event.data:
                try:
                    data = json.loads(event.data)
                    # 检查是否是我们期望的响应ID
                    if data.get('id') == expected_id:
                        return data
                    # 如果是error响应，也返回
                    if 'error' in data:
                        return data
                except json.JSONDecodeError:
                    print(f"无法解析SSE数据: {event.data}")

        return {"error": {"code": -1, "message": "No valid SSE response received"}}

    def initialize(self) -> bool:
        """初始化MCP会话"""
        print("=" * 60)
        print("初始化MCP会话...")
        print("=" * 60)

        params = {
            "protocolVersion": "0.1.0",
            "capabilities": {
                "roots": {
                    "listChanged": True
                },
                "sampling": {}
            },
            "clientInfo": {
                "name": "mcp-python-client",
                "version": "1.0.0"
            }
        }

        result = self._send_request("initialize", params)

        if "result" in result:
            self.initialized = True
            server_info = result["result"].get("serverInfo", {})
            print(f"✅ 初始化成功!")
            print(f"   服务器: {server_info.get('name', '未知')} v{server_info.get('version', '未知')}")
            print(f"   协议版本: {result['result'].get('protocolVersion', '未知')}")

            # 发送 initialized 通知（可选）
            self._send_notification("initialized", {})

            return True
        else:
            print(f"❌ 初始化失败: {result.get('error', {}).get('message', '未知错误')}")
            return False

    def _send_notification(self, method: str, params: Dict = None):
        """发送通知（不需要响应）"""
        if params is None:
            params = {}

        payload = {
            "jsonrpc": "2.0",
            "method": method,
            "params": params
        }

        request_headers = self.headers.copy()
        if self.session_id:
            request_headers['mcp-session-id'] = self.session_id

        try:
            self.session.post(
                self.url,
                headers=request_headers,
                json=payload,
                timeout=5
            )
        except:
            pass  # 忽略通知的错误

    def list_tools(self) -> List[Dict]:
        """获取工具列表"""
        if not self.initialized:
            print("警告: 会话未初始化，尝试自动初始化...")
            if not self.initialize():
                return []

        print("\n" + "=" * 60)
        print("获取工具列表...")
        print("=" * 60)

        result = self._send_request("tools/list")

        if "result" in result:
            tools = result["result"].get("tools", [])
            print(f"找到 {len(tools)} 个工具:")
            return tools
        else:
            print(f"错误: {result.get('error', {}).get('message', '未知错误')}")
            return []

    def list_resources(self) -> List[Dict]:
        """获取资源列表"""
        if not self.initialized:
            print("警告: 会话未初始化，尝试自动初始化...")
            if not self.initialize():
                return []

        print("\n" + "=" * 60)
        print("获取资源列表...")
        print("=" * 60)

        result = self._send_request("resources/list")

        if "result" in result:
            resources = result["result"].get("resources", [])
            print(f"找到 {len(resources)} 个资源:")
            return resources
        else:
            print(f"错误: {result.get('error', {}).get('message', '未知错误')}")
            return []

    def list_prompts(self) -> List[Dict]:
        """获取提示词列表"""
        if not self.initialized:
            print("警告: 会话未初始化，尝试自动初始化...")
            if not self.initialize():
                return []

        print("\n" + "=" * 60)
        print("获取提示词列表...")
        print("=" * 60)

        result = self._send_request("prompts/list")

        if "result" in result:
            prompts = result["result"].get("prompts", [])
            print(f"找到 {len(prompts)} 个提示词:")
            return prompts
        else:
            print(f"错误: {result.get('error', {}).get('message', '未知错误')}")
            return []

    def call_tool(self, tool_name: str, tool_args: Dict) -> Dict:
        if not self.initialized:
            print("警告: 会话未初始化，尝试自动初始化...")
            if not self.initialize():
                return []

        print("\n" + "=" * 60)
        print(f"调用工具：{tool_name}, 参数：{tool_args}.")
        print("=" * 60)

        params = {
            "name": tool_name,
            "arguments": tool_args
        }
        result = self._send_request("tools/call", params)

        # print(f"调用工具 result: {result}")
        if "result" in result:
            return result["result"].get("content", [])
        else:
            print(f"错误: {result.get('error', {}).get('message', '未知错误')}")
            return {}

    def get_prompt(self, prompt_name: str, prompt_args: Dict):
        if not self.initialized:
            print("警告: 会话未初始化，尝试自动初始化...")
            if not self.initialize():
                return []

        print("\n" + "=" * 60)
        print(f"获取提示词：{prompt_name}")
        print("=" * 60)

        params = {
            "name": prompt_name,
            "arguments": prompt_args
        }
        result = self._send_request("prompts/get", params)

        # print(f"获取提示词 result: {result}")
        if "result" in result:
            return result["result"].get("messages", [])
        else:
            print(f"错误: {result.get('error', {}).get('message', '未知错误')}")
            return {}


# 使用示例
def main():
    # 创建客户端
    client = MCPClient("http://127.0.0.1:8000", "/mcp")

    # 1. 初始化会话
    if not client.initialize():
        print("初始化失败，退出")
        return

    # 2. 获取工具列表
    tools = client.list_tools()
    for i, tool in enumerate(tools, 1):
        print(f"\n{i}. {tool.get('name', '未知')}")
        print(f"   描述: {tool.get('description', '无')}")
        if 'inputSchema' in tool:
            print(f"   参数: {json.dumps(tool['inputSchema'], indent=2, ensure_ascii=False)}")

    # 3. 获取资源列表
    resources = client.list_resources()
    for i, resource in enumerate(resources, 1):
        print(f"\n{i}. {resource.get('uri', '未知')}")
        print(f"   名称: {resource.get('name', '无')}")
        print(f"   描述: {resource.get('description', '无')}")

    # 4. 获取提示词列表
    prompts = client.list_prompts()
    for i, prompt in enumerate(prompts, 1):
        print(f"\n{i}. {prompt.get('name', '未知')}")
        print(f"   描述: {prompt.get('description', '无')}")
        if 'arguments' in prompt:
            print(f"   参数: {json.dumps(prompt['arguments'], indent=2, ensure_ascii=False)}")

    # 5. 调用工具
    result = client.call_tool("add" , {"a": 1, "b": 2})
    print("Tool call:", result)

    # 6. 获取提示词
    result = client.get_prompt("greet_user", {"name": "greet_user", "style" : "formal"})
    print("Prompt:", result)

if __name__ == "__main__":
    main()