from time import sleep
from selenium import webdriver
driver = webdriver.Chrome()
url = "http://fe-xianyun-web.itheima.net/"
driver.get(url)
driver.maximize_window()

# 定位"登录/注册"文本链接
# driver.find_element_by_class_name("account-link").click()
# sleep(2)

# 定位用户名输入框
# driver.find_element_by_xpath('//*[@id="__layout"]/div/div[1]/div/div/form/div[1]/div/div/input')
# 定位密码输入框
# driver.find_element_by_xpath('//*[@id="__layout"]/div/div[1]/div/div/form/div[2]/div/div/input')
# 定位"登录"按钮
# driver.find_element_by_xpath('//*[@id="__layout"]/div/div[1]/div/div/form/button').click()
# sleep(2)

# 定位“搜索城市”输入框
driver.find_element_by_xpath('//*[@id="__layout"]/div/section/div[2]/div/div[2]/input').send_keys("北京")
sleep(2)

# 定位"搜索"按钮
driver.find_element_by_class_name("el-icon-search").click()
sleep(2)

# 将搜索到的结果截图保存
driver.get_screenshot_as_file("/Users/zhanghao/Desktop/my_course_softwareTest_learn/softwareTest_learn/src/chapter06/Chapter06/beijing.png")

print("自动登录和自动搜索城市测试通过")
driver.quit()