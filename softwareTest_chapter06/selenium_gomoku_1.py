"""
测试：打开网页，获取网页是否成功
"""
from selenium import webdriver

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

# todo 判断获取网页是否成功
print("==============================")
print(driver.title=="五子棋")
print("==============================")

input("按回车退出")

driver.quit()


