"""
conda activate softwareTest
pip install requests==2.32.4
"""

import unittest
import requests

# 配置基础URL（后端服务地址）
BASE_URL = "http://127.0.0.1:5000/api"

class TestStudentCourseSystem(unittest.TestCase):
    """学生选课系统API自动化测试类"""

    def setUp(self):
        """每个测试方法执行前的初始化操作（可选）"""
        self.session = requests.Session()  # 复用会话，提升效率
        # 测试用例中固定使用的测试数据
        self.valid_student_id = "S001"    # 有效学号
        self.invalid_student_id = "S999"  # 无效学号
        self.valid_course_id = "C002"     # 有效课程编号
        self.invalid_course_id = "C999"   # 无效课程编号

    def tearDown(self):
        """每个测试方法执行后的清理操作（可选）"""
        self.session.close()

    # ---------------------- 测试学生相关接口 ----------------------
    def test_get_all_students(self):
        """测试获取所有学生接口（正常场景）"""
        url = f"{BASE_URL}/students"
        response = self.session.get(url)
        # 断言响应状态码为200
        self.assertEqual(response.status_code, 200)
        # 断言返回的JSON格式正确，code为200
        res_json = response.json()
        self.assertEqual(res_json["code"], 200)
        self.assertEqual(res_json["msg"], "查询成功")
        # 断言返回数据为非空列表（初始有3个学生）
        self.assertIsInstance(res_json["data"], list)
        self.assertGreater(len(res_json["data"]), 0)

    def test_get_student_by_valid_id(self):
        """测试根据有效学号查询学生（正常场景）"""
        url = f"{BASE_URL}/students/{self.valid_student_id}"
        response = self.session.get(url)
        res_json = response.json()
        # 断言状态码和返回信息
        self.assertEqual(response.status_code, 200)
        self.assertEqual(res_json["code"], 200)
        # 断言返回的学生学号正确
        self.assertEqual(res_json["data"]["student_id"], self.valid_student_id)

    def test_get_student_by_invalid_id(self):
        """测试根据无效学号查询学生（异常场景）"""
        url = f"{BASE_URL}/students/{self.invalid_student_id}"
        response = self.session.get(url)
        res_json = response.json()
        # 断言返回404状态
        self.assertEqual(response.status_code, 200)  # Flask接口本身返回200，内部code为404
        self.assertEqual(res_json["code"], 404)
        self.assertEqual(res_json["msg"], "学生不存在")
        self.assertIsNone(res_json["data"])

    # ---------------------- 测试课程相关接口 ----------------------
    def test_get_all_courses(self):
        """测试获取所有课程接口（正常场景）"""
        url = f"{BASE_URL}/courses"
        response = self.session.get(url)
        res_json = response.json()
        # 断言基础响应
        self.assertEqual(response.status_code, 200)
        self.assertEqual(res_json["code"], 200)
        # 断言返回数据包含课程名称和教师姓名字段
        self.assertIsInstance(res_json["data"], list)
        if len(res_json["data"]) > 0:
            self.assertIn("course_id", res_json["data"][0])
            self.assertIn("teacher_name", res_json["data"][0])

    # ---------------------- 测试选课相关接口 ----------------------
    def test_select_course_success(self):
        """测试正常选课（成功场景）"""
        url = f"{BASE_URL}/select_course"
        # 测试数据：S003选C002（初始未选）
        payload = {
            "student_id": "S003",
            "course_id": "C002"
        }
        response = self.session.post(url, json=payload)
        res_json = response.json()
        # 断言选课成功
        self.assertEqual(response.status_code, 200)
        self.assertEqual(res_json["code"], 200)
        self.assertEqual(res_json["msg"], "选课成功")

    def test_select_course_duplicate(self):
        """测试重复选课（异常场景）"""
        url = f"{BASE_URL}/select_course"
        # 测试数据：S001选C001（初始已选）
        payload = {
            "student_id": "S001",
            "course_id": "C001"
        }
        response = self.session.post(url, json=payload)
        res_json = response.json()
        # 断言重复选课提示
        self.assertEqual(res_json["code"], 400)
        self.assertEqual(res_json["msg"], "已选过该课程，无需重复选课")

    def test_select_course_invalid_student(self):
        """测试选课-学生不存在（异常场景）"""
        url = f"{BASE_URL}/select_course"
        payload = {
            "student_id": self.invalid_student_id,
            "course_id": self.valid_course_id
        }
        response = self.session.post(url, json=payload)
        res_json = response.json()
        self.assertEqual(res_json["code"], 404)
        self.assertEqual(res_json["msg"], "学生不存在")

    def test_select_course_missing_params(self):
        """测试选课-参数缺失（异常场景）"""
        url = f"{BASE_URL}/select_course"
        # 只传student_id，缺少course_id
        payload = {"student_id": self.valid_student_id}
        response = self.session.post(url, json=payload)
        res_json = response.json()
        self.assertEqual(res_json["code"], 400)
        self.assertEqual(res_json["msg"], "参数缺失")

    def test_cancel_course_success(self):
        """测试正常取消选课（成功场景）"""
        url = f"{BASE_URL}/cancel_course"
        # 先选再取消：S003选C002后取消
        payload = {
            "student_id": "S003",
            "course_id": "C002"
        }
        response = self.session.post(url, json=payload)
        res_json = response.json()
        self.assertEqual(res_json["code"], 200)
        self.assertEqual(res_json["msg"], "取消选课成功")

    def test_cancel_course_not_selected(self):
        """测试取消未选的课程（异常场景）"""
        url = f"{BASE_URL}/cancel_course"
        # S002未选C002，取消该课程
        payload = {
            "student_id": "S002",
            "course_id": "C002"
        }
        response = self.session.post(url, json=payload)
        res_json = response.json()
        self.assertEqual(res_json["code"], 400)
        self.assertEqual(res_json["msg"], "未选该课程，无法取消")

    def test_get_student_courses(self):
        """测试查看学生已选课程（正常场景）"""
        url = f"{BASE_URL}/student_courses/{self.valid_student_id}"
        response = self.session.get(url)
        res_json = response.json()
        self.assertEqual(res_json["code"], 200)
        self.assertIsInstance(res_json["data"], list)
        # 断言S001至少选了1门课（初始选了C001）
        self.assertGreater(len(res_json["data"]), 0)

if __name__ == '__main__':
    # 运行所有测试用例，生成详细报告
    unittest.main(verbosity=2)