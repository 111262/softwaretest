import time
from selenium import webdriver
import unittest
class UntitledTestCase(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        # 设置浏览器窗口最大化
        self.driver.maximize_window()
        # 设置等待时间
        self.driver.implicitly_wait(10)
        self.driver.get("http://xczx2-portal.itheima.net/")
    def test_web_page_jump(self, expect_one="最新", expect_two="获取验证码"):
        # 定位"课程"链接文本并单击
        self.driver.find_element_by_id("course-page").click()
        time.sleep(2)
        # 通过获取页面中"最新"文本判断课程页面是否跳转成功
        newest = self.driver.find_element_by_link_text("最新").text
        assert expect_one == newest
        print("课程页面跳转成功")
        # 定位"注册"链接文本并单击
        self.driver.find_element_by_link_text("注册").click()
        time.sleep(2)
        # 通过获取注册页面中的"获取验证码"文本判断注册页面是否跳转成功
        verification_code = self.driver.find_element_by_xpath\
            ("/html/body/div/div/div[4]/form/div[2]"
             "/div/div/div[2]/button/span").text
        if expect_two == verification_code:
            print("注册页面跳转成功")
        else:
            print("注册页面跳转失败")
        # 定位"返回首页"链接文本并单击
        self.driver.find_element_by_link_text("返回首页").click()
        time.sleep(2)
        print("返回首页面跳转成功")
    def tearDown(self):
        self.driver.quit()
if __name__ == "__main__":
    unittest.main()
