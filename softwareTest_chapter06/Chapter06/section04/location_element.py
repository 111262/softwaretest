from selenium import webdriver
driver = webdriver.Chrome()
url = "http://hmshop-test.itheima.net/"
driver.get(url)

# 定位搜索商品输入框
driver.find_element_by_name("q")

# 定位"搜索"按钮
driver.find_element_by_xpath('//*[@id="searchForm"]/button')

# 定位"购物车"文本超链接
driver.find_element_by_class_name("c-n")

input("按回车退出")

driver.quit()
