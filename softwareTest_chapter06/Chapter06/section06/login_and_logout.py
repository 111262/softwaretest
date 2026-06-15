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
        # 访问学成在线教育平台
        self.driver.get("http://xczx2-portal.itheima.net/")
    def test_login_and_logout(self, expect="13810000002"):
        driver = self.driver
        # 定位"登录"文本链接并单击
        driver.find_element_by_link_text("登录").click()
        username = driver.find_element_by_xpath("/html/body/div/div/div[3]"
                                                "/form/div[1]/div/div/input")
        username.clear()
        username.send_keys("13810000002")
        password = driver.find_element_by_xpath("/html/body/div/div/div[3]"
                                                "/form/div[2]/div/div/input")
        password.clear()
        password.send_keys("123456")
        # 定位"个人中心"文本链接并单击
        driver.find_element_by_class_name("el-button--primary").click()
        time.sleep(2)
        # 判断是否成功登录
        account = self.driver.find_element_by_class_name("dropbtn").text
        assert expect == account
        # 定位"个人中心"文本链接并单击
        driver.find_element_by_link_text("个人中心").click()
        time.sleep(2)
        # 定位"退出"文本链接并单击
        driver.find_element_by_class_name("glyphicon-log-out").click()
        print("成功退出学成在线教育平台")
    def tearDown(self):
        self.driver.quit()
if __name__ == "__main__":
    unittest.main()
