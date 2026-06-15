"""
conda activate softwareTest
pip install pymysql==1.1.2
"""

import pymysql

DB_CONFIG = {
    'host': 'localhost',    # 数据库主机
    'port': 3306,           # 端口
    'user': 'root',         # 用户名（根据自己的MySQL修改）
    'password': '123456a?',  # 密码（必填）
    'database': 'student_course_system',  # 数据库名
    'charset': 'utf8mb4'
}

def get_db_connection():
    """获取数据库连接"""
    try:
        conn = pymysql.connect(**DB_CONFIG)
        return conn
    except pymysql.Error as e:
        print(f"数据库连接失败：{e}")
        return None

def close_db_connection(conn, cursor):
    """关闭数据库连接和游标"""
    if cursor:
        cursor.close()
    if conn:
        conn.close()

if __name__ == '__main__':
    conn = get_db_connection()
    try:
        cursor = conn.cursor(pymysql.cursors.DictCursor)  # 返回字典格式
        sql = "SHOW DATABASES;"
        cursor.execute(sql)
        databases = cursor.fetchall()
        for database in databases:
            print(database)
    except pymysql.Error as e:
        print(e)
    finally:
        close_db_connection(conn, cursor)

