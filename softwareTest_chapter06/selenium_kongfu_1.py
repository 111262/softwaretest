from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# 初始化Selenium3驱动
driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.maximize_window()

try:
    # 1. 打开游戏页面（替换为你的HTML文件路径）
    driver.get("file:///Users/zhanghao/Desktop/my_course_softwareTest_learn/softwareTest_learn/src/chapter06/kongfu01.html")
    time.sleep(2)

    # 2. 定位并点击“阳”单元格（第7行第2列）
    # 单元格选择器：第7行（索引6）第2列（索引1）
    """
    cell.className = "word-cell";
    cell.dataset.row = rowIdx;
    cell.dataset.col = colIdx;
    """
    yang_cell = driver.find_element(
        By.CSS_SELECTOR, ".word-cell[data-row='6'][data-col='1']"
    )
    yang_cell.click()
    time.sleep(1)
    # 验证是否选中
    assert "selected" in yang_cell.get_attribute("class"), "“阳”未选中"
    print("“阳”单元格选中成功")

    # 3. 点击“真”单元格（第6行第3列）
    zhen_cell = driver.find_element(
        By.CSS_SELECTOR, ".word-cell[data-row='5'][data-col='2']"
    )
    zhen_cell.click()
    time.sleep(1)
    assert "selected" in zhen_cell.get_attribute("class"), "“真”未选中"
    print("“真”单元格选中成功")

    # 4. 验证是否触发武功匹配（示例：等待弹窗）
    try:
        alert = driver.switch_to.alert
        assert "找到武功" in alert.text
        print(f"成功匹配武功：{alert.text}")
        alert.accept()
    except:
        print("暂未匹配到武功（需选中更多文字）")

finally:
    # 5. 关闭浏览器
    time.sleep(3)
    driver.quit()