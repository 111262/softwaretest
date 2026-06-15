"""
python=3.8
selenium==3.141.0
urllib3==1.26.15
https://www.selenium.dev/zh-cn/documentation/webdriver/getting_started/first_script/
"""
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.selenium.dev/selenium/web/web-form.html")

title = driver.title
print(title)

"""
Synchronizing the code with the current state of the browser 
is one of the biggest challenges with Selenium, 
and doing it well is an advanced topic.

Essentially you want to make sure that 
the element is on the page 
before you attempt to locate it 
and 
the element is in an interactable state 
before you attempt to interact with it.

An implicit wait is rarely the best solution, 
but it’s the easiest to demonstrate here, 
so we’ll use it as a placeholder.
"""
driver.implicitly_wait(5)

# 查找元素
text_box = driver.find_element(
    by=By.NAME,  # 通过元素 name 属性定位
    value="my-text"
)
submit_button = driver.find_element(
    by=By.CSS_SELECTOR,  # 通过 CSS 选择器定位
    value="button"
)

# 操作元素
text_box.send_keys("Selenium")
driver.implicitly_wait(5)
submit_button.click()

# 获取元素信息
message = driver.find_element(
    by=By.ID,  # 通过元素 id 属性定位
    value="message"
)
text = message.text
print(text)

input("按回车退出")

# 结束会话
driver.quit()




