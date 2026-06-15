import unittest
import time
import warnings  # 新增：处理警告
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, StaleElementReferenceException

class TestTodoUI(unittest.TestCase):
    """待办事项UI自动化测试类（Selenium3）"""

    def setUp(self):
        """测试前初始化：打开浏览器、访问页面、清空现有待办"""
        # 新增：过滤urllib3的DeprecationWarning警告
        warnings.filterwarnings("ignore", category=DeprecationWarning)

        # 初始化Chrome浏览器
        self.driver = webdriver.Chrome()
        # 设置隐式等待（全局，元素未加载时等待5秒）
        self.driver.implicitly_wait(5)
        # 窗口最大化
        self.driver.maximize_window()

        # 访问前端页面（替换为你的实际地址）
        # 推荐用本地临时服务器：cd frontend && python -m http.server 8000
        self.driver.get("http://127.0.0.1:3000")

        # 清空现有待办（修复元素过时问题）
        self.clear_all_todos()

    def tearDown(self):
        """测试后清理：关闭浏览器"""
        time.sleep(2)
        self.driver.quit()

    def clear_all_todos(self):
        """清空页面上所有待办事项（修复StaleElementReferenceException）"""
        # 循环删除，直到无待办（每次删除后重新获取列表，避免元素过时）
        while True:
            try:
                # 每次循环都重新获取待办列表（关键修复点）
                todo_items = WebDriverWait(self.driver, 3).until(
                    EC.presence_of_all_elements_located((By.CLASS_NAME, "todo-item"))
                )
                if not todo_items:
                    break  # 无待办则退出循环

                # 只取第一个待办（避免遍历过时列表）
                first_todo = todo_items[0]
                # 显式等待删除按钮可点击
                delete_btn = WebDriverWait(self.driver, 3).until(
                    EC.element_to_be_clickable((By.CLASS_NAME, "delete-btn"))
                )
                delete_btn.click()

                # 处理删除确认弹窗
                confirm_alert = self.driver.switch_to.alert
                confirm_alert.accept()

                # 等待页面刷新（接口请求完成）
                time.sleep(0.8)
            except (TimeoutException, NoSuchElementException, StaleElementReferenceException):
                # 无待办或元素过时，退出循环
                break

    def get_todo_items(self):
        """获取当前页面所有待办项元素（每次调用都重新获取）"""
        try:
            # 显式等待列表加载后再获取
            WebDriverWait(self.driver, 3).until(
                EC.presence_of_element_located((By.ID, "todo-list"))
            )
            return self.driver.find_elements(By.CLASS_NAME, "todo-item")
        except (NoSuchElementException, TimeoutException):
            return []

    def test_1_add_todo_success(self):
        """测试：添加有效内容的待办（正常场景）"""
        todo_content = "Selenium测试待办事项"

        # 1. 定位输入框，输入内容
        input_box = self.driver.find_element(By.ID, "todo-input")
        input_box.clear()
        input_box.send_keys(todo_content)

        # 2. 点击添加按钮
        add_btn = self.driver.find_element(By.ID, "add-btn")
        add_btn.click()

        # 3. 等待列表刷新，验证待办添加成功
        WebDriverWait(self.driver, 3).until(
            EC.presence_of_element_located((By.CLASS_NAME, "todo-content"))
        )
        todo_items = self.get_todo_items()

        self.assertEqual(len(todo_items), 1, "添加待办后数量错误")
        todo_content_elem = todo_items[0].find_element(By.CLASS_NAME, "todo-content")
        self.assertEqual(todo_content_elem.text, todo_content, "添加的待办内容错误")
        self.assertFalse("completed" in todo_items[0].get_attribute("class"), "新待办默认状态错误")

    def test_2_add_todo_fail_empty(self):
        """测试：添加空内容的待办（异常场景）"""
        # 1. 定位输入框，清空并点击添加
        input_box = self.driver.find_element(By.ID, "todo-input")
        input_box.clear()
        add_btn = self.driver.find_element(By.ID, "add-btn")
        add_btn.click()

        # 2. 处理alert弹窗（提示“请输入待办内容！”）
        alert = WebDriverWait(self.driver, 3).until(
            EC.alert_is_present()  # 显式等待弹窗出现
        )
        alert_text = alert.text
        alert.accept()

        # 3. 验证弹窗提示正确，且无待办添加
        self.assertEqual(alert_text, "请输入待办内容！", "空输入提示文案错误")
        todo_items = self.get_todo_items()
        self.assertEqual(len(todo_items), 0, "空输入时不应添加待办")

    def test_3_toggle_todo_completed(self):
        """测试：标记待办为完成状态"""
        # 先添加一个待办
        self.test_1_add_todo_success()

        # 1. 定位待办内容区域，点击标记完成
        todo_item = self.get_todo_items()[0]
        content_elem = todo_item.find_element(By.CLASS_NAME, "todo-content")
        content_elem.click()

        # 2. 等待状态刷新（接口请求延迟）
        time.sleep(1)

        # 3. 重新获取待办元素，验证完成状态
        todo_item_refresh = self.get_todo_items()[0]
        self.assertTrue("completed" in todo_item_refresh.get_attribute("class"), "标记完成状态失败")

    def test_4_delete_todo(self):
        """测试：删除待办事项"""
        # 先添加一个待办
        self.test_1_add_todo_success()
        initial_count = len(self.get_todo_items())

        # 1. 点击删除按钮
        todo_item = self.get_todo_items()[0]
        delete_btn = todo_item.find_element(By.CLASS_NAME, "delete-btn")
        delete_btn.click()

        # 2. 处理确认弹窗（显式等待弹窗）
        confirm_alert = WebDriverWait(self.driver, 3).until(
            EC.alert_is_present()
        )
        confirm_alert.accept()

        # 3. 等待删除后刷新
        time.sleep(1)

        # 4. 验证待办已删除
        final_count = len(self.get_todo_items())
        self.assertEqual(final_count, initial_count - 1, "删除待办后数量错误")
        self.assertEqual(final_count, 0, "待办未被成功删除")

if __name__ == '__main__':
    # 执行测试，输出详细结果
    unittest.main(verbosity=2)