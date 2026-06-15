"""
测试：点击“选择黑子”按钮，“选择黑子”按钮是否被按下
"""
from selenium import webdriver
from selenium.webdriver.common.by import By

# todo 初始化driver
driver = webdriver.Chrome()
# driver.implicitly_wait(5)

# todo 最大化窗口
driver.maximize_window()
# driver.implicitly_wait(5)

# todo 打开网页
driver.get("file:///Users/zhanghao/Desktop/my_course_softwareTest_learn/softwareTest_learn/src/chapter06/gomoku_final.html")
# driver.implicitly_wait(5)

print("已打开网页")

# todo 查找“选择黑子”按钮
black_btn = driver.find_element(by=By.ID, value="blackSelect")

# todo 点击“选择黑子”按钮
black_btn.click()

print("已选择黑子")

# todo 判断“选择黑子”按钮是否被按下
print("==============================")
print("active" in black_btn.get_attribute("class"))
print("==============================")

input("按回车退出")

driver.quit()


