"""
测试：点击重新开始，是否重新开始
"""
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

def click_chess_point(grid_x, grid_y):
    chessboard = driver.find_element(by=By.ID, value="chessboard")
    location = chessboard.location  # 棋盘左上角坐标 {'x': 100, 'y': 200}
    # 计算交叉点的绝对坐标（匹配五子棋网页的布局逻辑）
    target_x = location["x"] + 20 + (grid_x * 30)
    target_y = location["y"] + 20 + (grid_y * 30)
    # Selenium3 模拟鼠标精准点击（ActionChains）
    action = ActionChains(driver)
    # 移动到交叉点坐标 → 点击 → 执行操作
    action.move_by_offset(target_x, target_y).click().perform()
    print(f"已在交叉点({grid_x},{grid_y})落子")
    # 重置鼠标位置（避免偏移累积）
    action.reset_actions()

def check_winner():
    try:
        result_modal = driver.find_element(by=By.ID, value="resultModal")
        # 获取弹窗的display样式（判断是否显示）
        display_style = result_modal.value_of_css_property("display")
        if display_style != "none":
            # 获取获胜提示文本
            result_text = driver.find_element(by=By.ID, value="resultText").text
            print(f"游戏结果：{result_text}")
            return True
        return False
    except Exception as e:
        print(f"检测获胜状态失败：{e}")
        return False

if __name__ == '__main__':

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

    # todo 连下五个子
    click_chess_point(7,7)
    black_btn.click()
    click_chess_point(8,8)
    black_btn.click()
    click_chess_point(9,9)
    black_btn.click()
    click_chess_point(10,10)
    black_btn.click()
    click_chess_point(11,11)

    print("已下五个子")

    # todo 点击重新开始
    restart_btn = driver.find_element(by=By.ID, value="restartBtn")
    restart_btn.click()

    print("已重新开始")

    # todo 判断是否重新开始
    print("不好判断?????????????????????????????????????????")

    input("按回车退出")

    driver.quit()


