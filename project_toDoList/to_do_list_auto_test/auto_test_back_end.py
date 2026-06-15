"""
conda activate softwareTest
pip install requests==2.32.4
"""

import unittest
import requests

# 后端API基础地址
BASE_URL = "http://127.0.0.1:5000/api"

class TestTodoAPI(unittest.TestCase):
    """待办事项API自动化测试类"""

    def setUp(self):
        """每个测试用例执行前的初始化操作：清空现有待办，确保测试环境干净"""
        # 先获取所有待办，再逐个删除
        response = requests.get(f"{BASE_URL}/todos")
        if response.status_code == 200:
            todos = response.json()
            for todo in todos:
                requests.delete(f"{BASE_URL}/todos/{todo['id']}")
        # 初始化一个测试用的待办（方便后续测试更新/删除）
        self.test_todo = {
            "content": "自动化测试待办"
        }
        # 添加测试待办，并记录其ID
        add_response = requests.post(
            f"{BASE_URL}/todos",
            json=self.test_todo
        )
        if add_response.status_code == 201:
            self.test_todo_id = add_response.json()["id"]
        else:
            self.test_todo_id = None

    def tearDown(self):
        """每个测试用例执行后的清理操作：删除测试产生的待办"""
        if self.test_todo_id:
            requests.delete(f"{BASE_URL}/todos/{self.test_todo_id}")

    def test_1_get_todos(self):
        """测试GET /api/todos：获取所有待办（正常场景）"""
        # 发送GET请求
        response = requests.get(f"{BASE_URL}/todos")
        # 断言状态码为200
        self.assertEqual(response.status_code, 200, "获取待办列表失败，状态码错误")
        # 断言返回结果是列表类型
        self.assertIsInstance(response.json(), list, "返回结果不是列表类型")

    def test_2_add_todo_success(self):
        """测试POST /api/todos：添加待办（正常场景，content有效）"""
        new_todo = {"content": "新增自动化测试待办"}
        # 发送POST请求
        response = requests.post(
            f"{BASE_URL}/todos",
            json=new_todo,
            headers={"Content-Type": "application/json"}
        )
        # 断言状态码为201（创建成功）
        self.assertEqual(response.status_code, 201, "添加待办失败，状态码错误")
        # 断言返回的待办内容与输入一致
        res_data = response.json()
        self.assertEqual(res_data["content"], new_todo["content"], "新增待办内容不一致")
        # 断言completed默认是False
        self.assertEqual(res_data["completed"], False, "新增待办completed默认值错误")

    def test_3_add_todo_fail_no_content(self):
        """测试POST /api/todos：添加待办（异常场景，无content参数）"""
        # 发送无content的POST请求
        response = requests.post(
            f"{BASE_URL}/todos",
            json={},  # 空JSON，无content
            headers={"Content-Type": "application/json"}
        )
        # 断言状态码为400（参数错误）
        self.assertEqual(response.status_code, 400, "无content时状态码错误")
        # 断言返回错误提示
        self.assertIn("待办内容不能为空", response.json()["error"], "错误提示不一致")

    def test_4_add_todo_fail_empty_content(self):
        """测试POST /api/todos：添加待办（异常场景，content为空）"""
        # 发送content为空的POST请求
        response = requests.post(
            f"{BASE_URL}/todos",
            json={"content": ""},
            headers={"Content-Type": "application/json"}
        )
        # 断言状态码为400
        # todo 这是一个bug，服务器返回了201
        self.assertEqual(response.status_code, 400, "content为空时状态码错误")
        self.assertIn("待办内容不能为空", response.json()["error"], "错误提示不一致")

    def test_5_delete_todo_success(self):
        """测试DELETE /api/todos/<id>：删除待办（正常场景，id存在）"""
        if not self.test_todo_id:
            self.skipTest("测试待办ID不存在，跳过该用例")
        # 发送DELETE请求
        response = requests.delete(f"{BASE_URL}/todos/{self.test_todo_id}")
        # 断言状态码为200
        self.assertEqual(response.status_code, 200, "删除待办失败，状态码错误")
        # 断言返回成功提示
        self.assertEqual(response.json()["message"], "删除成功", "删除提示不一致")
        # 验证待办已被删除（再次GET，检查id是否存在）
        get_response = requests.get(f"{BASE_URL}/todos")
        todos = get_response.json()
        todo_ids = [todo["id"] for todo in todos]
        self.assertNotIn(self.test_todo_id, todo_ids, "待办未被成功删除")

    def test_6_delete_todo_fail_invalid_id(self):
        """测试DELETE /api/todos/<id>：删除待办（异常场景，id不存在）"""
        # 用一个明显不存在的id（比如9999）
        invalid_id = 9999
        response = requests.delete(f"{BASE_URL}/todos/{invalid_id}")
        # 后端逻辑：删除不存在的id也返回200（因为只是过滤列表），这里按后端逻辑断言
        self.assertEqual(response.status_code, 200, "删除不存在的待办状态码错误")

    def test_7_update_todo_success(self):
        """测试PUT /api/todos/<id>：更新待办状态（正常场景，id存在）"""
        if not self.test_todo_id:
            self.skipTest("测试待办ID不存在，跳过该用例")
        # 发送PUT请求，将completed改为True
        update_data = {"completed": True}
        response = requests.put(
            f"{BASE_URL}/todos/{self.test_todo_id}",
            json=update_data,
            headers={"Content-Type": "application/json"}
        )
        # 断言状态码为200
        self.assertEqual(response.status_code, 200, "更新待办状态失败，状态码错误")
        # 断言completed已改为True
        self.assertEqual(response.json()["completed"], True, "待办状态未更新成功")

    def test_8_update_todo_fail_invalid_id(self):
        """测试PUT /api/todos/<id>：更新待办状态（异常场景，id不存在）"""
        invalid_id = 9999
        update_data = {"completed": True}
        response = requests.put(
            f"{BASE_URL}/todos/{invalid_id}",
            json=update_data,
            headers={"Content-Type": "application/json"}
        )
        # 断言状态码为404
        self.assertEqual(response.status_code, 404, "更新不存在的待办状态码错误")
        # 断言返回错误提示
        self.assertIn("待办事项不存在", response.json()["error"], "更新错误提示不一致")

if __name__ == '__main__':
    # 执行所有测试用例，输出详细结果
    # verbosity是一个选项，表示测试结果的信息复杂度
    unittest.main(verbosity=2)