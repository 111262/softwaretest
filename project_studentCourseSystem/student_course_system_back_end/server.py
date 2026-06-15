"""
conda activate softwareTest
pip install flask==3.0.3
pip install pymysql==1.1.2
"""

from flask import Flask, request, jsonify
import pymysql

# 初始化Flask应用
app = Flask(__name__)

# ---------------------- 数据库配置 ----------------------
DB_CONFIG = {
    'host': 'localhost',    # 数据库主机
    'port': 3306,           # 端口
    'user': 'root',         # 用户名（根据自己的MySQL修改）
    'password': '123456a?',  # 密码（必填）
    'database': 'student_course_system',  # 数据库名
    'charset': 'utf8mb4'
}

# ---------------------- 数据库工具函数 ----------------------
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

# ---------------------- 学生相关API ----------------------
@app.route('/api/students', methods=['GET'])
def get_all_students():
    """获取所有学生信息"""
    conn = get_db_connection()
    if not conn:
        return jsonify({"code": 500, "msg": "数据库连接失败", "data": None})

    try:
        cursor = conn.cursor(pymysql.cursors.DictCursor)  # 返回字典格式
        sql = "SELECT * FROM students"
        cursor.execute(sql)
        students = cursor.fetchall()
        return jsonify({"code": 200, "msg": "查询成功", "data": students})
    except pymysql.Error as e:
        return jsonify({"code": 500, "msg": f"查询失败：{e}", "data": None})
    finally:
        close_db_connection(conn, cursor)

@app.route('/api/students/<student_id>', methods=['GET'])
def get_student_by_id(student_id):
    """根据学号查询学生信息"""
    conn = get_db_connection()
    if not conn:
        return jsonify({"code": 500, "msg": "数据库连接失败", "data": None})

    try:
        cursor = conn.cursor(pymysql.cursors.DictCursor)
        sql = "SELECT * FROM students WHERE student_id = %s"
        cursor.execute(sql, (student_id,))
        student = cursor.fetchone()
        if student:
            return jsonify({"code": 200, "msg": "查询成功", "data": student})
        else:
            return jsonify({"code": 404, "msg": "学生不存在", "data": None})
    except pymysql.Error as e:
        return jsonify({"code": 500, "msg": f"查询失败：{e}", "data": None})
    finally:
        close_db_connection(conn, cursor)

# ---------------------- 课程相关API ----------------------
@app.route('/api/courses', methods=['GET'])
def get_all_courses():
    """获取所有课程信息（关联教师姓名）"""
    conn = get_db_connection()
    if not conn:
        return jsonify({"code": 500, "msg": "数据库连接失败", "data": None})

    try:
        cursor = conn.cursor(pymysql.cursors.DictCursor)
        sql = """
        SELECT c.*, t.name AS teacher_name 
        FROM courses c
        LEFT JOIN teachers t ON c.teacher_id = t.id
        """
        cursor.execute(sql)
        courses = cursor.fetchall()
        return jsonify({"code": 200, "msg": "查询成功", "data": courses})
    except pymysql.Error as e:
        return jsonify({"code": 500, "msg": f"查询失败：{e}", "data": None})
    finally:
        close_db_connection(conn, cursor)

# ---------------------- 选课相关API ----------------------
@app.route('/api/select_course', methods=['POST'])
def select_course():
    """学生选课接口
    请求参数（JSON）：
    {
        "student_id": "S001",  // 学号
        "course_id": "C002"    // 课程编号
    }
    """
    data = request.get_json()
    if not data or not data.get('student_id') or not data.get('course_id'):
        return jsonify({"code": 400, "msg": "参数缺失", "data": None})

    conn = get_db_connection()
    if not conn:
        return jsonify({"code": 500, "msg": "数据库连接失败", "data": None})

    try:
        cursor = conn.cursor()
        # 1. 获取学生ID（从学号转换为表的主键ID）
        cursor.execute("SELECT id FROM students WHERE student_id = %s", (data['student_id'],))
        student_id_db = cursor.fetchone()
        if not student_id_db:
            return jsonify({"code": 404, "msg": "学生不存在", "data": None})
        student_id_db = student_id_db[0]

        # 2. 获取课程ID（从课程编号转换为表的主键ID）
        cursor.execute("SELECT id FROM courses WHERE course_id = %s", (data['course_id'],))
        course_id_db = cursor.fetchone()
        if not course_id_db:
            return jsonify({"code": 404, "msg": "课程不存在", "data": None})
        course_id_db = course_id_db[0]

        # 3. 检查是否已选该课程
        cursor.execute(
            "SELECT * FROM student_courses WHERE student_id = %s AND course_id = %s",
            (student_id_db, course_id_db)
        )
        if cursor.fetchone():
            return jsonify({"code": 400, "msg": "已选过该课程，无需重复选课", "data": None})

        # 4. 插入选课记录
        cursor.execute(
            "INSERT INTO student_courses (student_id, course_id) VALUES (%s, %s)",
            (student_id_db, course_id_db)
        )
        conn.commit()  # 提交事务
        return jsonify({"code": 200, "msg": "选课成功", "data": None})
    except pymysql.Error as e:
        conn.rollback()  # 回滚事务
        return jsonify({"code": 500, "msg": f"选课失败：{e}", "data": None})
    finally:
        close_db_connection(conn, cursor)

@app.route('/api/cancel_course', methods=['POST'])
def cancel_course():
    """学生取消选课接口
    请求参数（JSON）：
    {
        "student_id": "S001",
        "course_id": "C002"
    }
    """
    data = request.get_json()
    if not data or not data.get('student_id') or not data.get('course_id'):
        return jsonify({"code": 400, "msg": "参数缺失", "data": None})

    conn = get_db_connection()
    if not conn:
        return jsonify({"code": 500, "msg": "数据库连接失败", "data": None})

    try:
        cursor = conn.cursor()
        # 1. 获取学生和课程的主键ID
        cursor.execute("SELECT id FROM students WHERE student_id = %s", (data['student_id'],))
        student_id_db = cursor.fetchone()
        if not student_id_db:
            return jsonify({"code": 404, "msg": "学生不存在", "data": None})
        student_id_db = student_id_db[0]

        cursor.execute("SELECT id FROM courses WHERE course_id = %s", (data['course_id'],))
        course_id_db = cursor.fetchone()
        if not course_id_db:
            return jsonify({"code": 404, "msg": "课程不存在", "data": None})
        course_id_db = course_id_db[0]

        # 2. 检查是否选过该课程
        cursor.execute(
            "SELECT * FROM student_courses WHERE student_id = %s AND course_id = %s",
            (student_id_db, course_id_db)
        )
        if not cursor.fetchone():
            return jsonify({"code": 400, "msg": "未选该课程，无法取消", "data": None})

        # 3. 删除选课记录
        cursor.execute(
            "DELETE FROM student_courses WHERE student_id = %s AND course_id = %s",
            (student_id_db, course_id_db)
        )
        conn.commit()
        return jsonify({"code": 200, "msg": "取消选课成功", "data": None})
    except pymysql.Error as e:
        conn.rollback()
        return jsonify({"code": 500, "msg": f"取消选课失败：{e}", "data": None})
    finally:
        close_db_connection(conn, cursor)

@app.route('/api/student_courses/<student_id>', methods=['GET'])
def get_student_courses(student_id):
    """查看学生已选课程"""
    conn = get_db_connection()
    if not conn:
        return jsonify({"code": 500, "msg": "数据库连接失败", "data": None})

    try:
        cursor = conn.cursor(pymysql.cursors.DictCursor)
        # 关联查询学生已选的课程信息
        sql = """
        SELECT s.student_id, s.name AS student_name, c.course_id, c.name AS course_name, 
               c.credit, t.name AS teacher_name, sc.select_time
        FROM student_courses sc
        JOIN students s ON sc.student_id = s.id
        JOIN courses c ON sc.course_id = c.id
        LEFT JOIN teachers t ON c.teacher_id = t.id
        WHERE s.student_id = %s
        """
        cursor.execute(sql, (student_id,))
        courses = cursor.fetchall()
        return jsonify({"code": 200, "msg": "查询成功", "data": courses})
    except pymysql.Error as e:
        return jsonify({"code": 500, "msg": f"查询失败：{e}", "data": None})
    finally:
        close_db_connection(conn, cursor)

# 启动应用
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)