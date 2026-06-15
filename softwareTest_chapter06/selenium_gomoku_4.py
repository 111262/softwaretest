"""
测试：下一个黑子，坐标上是否存在黑子
"""
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
import re

POINT_SPACING = 30
BOARD_MARGIN = 20

def get_chess_at_point(driver, target_x, target_y):
    """
    判断指定交叉点的棋子颜色
    :param driver: Selenium的webdriver对象
    :param target_x: 目标横向交叉点（0-14）
    :param target_y: 目标纵向交叉点（0-14）
    :return: "black"=黑子，"white"=白子，None=无棋子
    """
    # 棋盘核心参数（需和网页一致）

    try:
        # 1. 获取所有已落子的棋子元素
        chess_elements = driver.find_elements(by=By.CLASS_NAME, value="chess")

        # 2. 遍历每个棋子，计算其对应的交叉点
        for chess in chess_elements:
            # 获取棋子的left/top样式（如：left: 230px; top: 230px;）
            left_style = chess.value_of_css_property("left")
            top_style = chess.value_of_css_property("top")

            # 提取数值（去掉px）
            left_px = float(re.findall(r'\d+', left_style)[0])
            top_px = float(re.findall(r'\d+', top_style)[0])

            # 计算该棋子对应的交叉点坐标（反向推导）
            chess_x = round((left_px - BOARD_MARGIN) / POINT_SPACING)
            chess_y = round((top_px - BOARD_MARGIN) / POINT_SPACING)

            # 3. 匹配目标坐标
            if chess_x == target_x and chess_y == target_y:
                # 判断棋子颜色（class包含black/white）
                chess_class = chess.get_attribute("class")
                if "black" in chess_class:
                    return "black"
                elif "white" in chess_class:
                    return "white"

        # 无匹配棋子
        return None
    except Exception as e:
        print(f"判断交叉点棋子失败：{e}")
        return None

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

    # todo 获取棋盘对象
    chessboard = driver.find_element(by=By.ID, value="chessboard")

    # todo 获取棋盘的坐标
    location = chessboard.location  # 棋盘左上角坐标 {'x': 100, 'y': 200}

    # todo 设置棋子的相对坐标
    grid_x = 7
    grid_y = 7

    # todo 交叉点间距（px）
    POINT_SPACING = 30

    # todo 棋盘边距（px）
    BOARD_MARGIN = 20

    # todo 计算交叉点的绝对坐标（匹配五子棋网页的布局逻辑）
    target_x = location["x"] + BOARD_MARGIN + (grid_x * POINT_SPACING)
    target_y = location["y"] + BOARD_MARGIN + (grid_y * POINT_SPACING)

    # todo 模拟鼠标精准点击（ActionChains）
    action = ActionChains(driver)

    # todo 移动到交叉点坐标 → 点击 → 执行操作
    action.move_by_offset(target_x, target_y).click().perform()
    # driver.implicitly_wait(5)

    print(f"已在交叉点({grid_x},{grid_y})落子")

    # todo 重置鼠标位置（避免偏移累积）
    action.reset_actions()

    # todo 判断坐标上是否存在黑子
    result = get_chess_at_point(driver, grid_x, grid_y)
    print(result=="black")

    input("按回车退出")

    driver.quit()



