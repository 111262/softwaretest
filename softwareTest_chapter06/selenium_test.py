"""
python=3.8
selenium==3.141.0
urllib3==1.26.15
"""
from selenium import webdriver

driver = webdriver.Chrome()

# todo 尝试读取百度搜索的title
# driver.get("http://www.baidu.com")
# print(driver.title)

# todo 尝试读取本地文件
driver.get("file:///Users/zhanghao/Desktop/my_course_softwareTest_learn/softwareTest_learn/src/chapter06/test01.html")

input("按回车退出")

driver.quit()