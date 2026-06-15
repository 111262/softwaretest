"""
conda activate softwareTest
pip install flask==3.0.3
pip install flask-cors==5.0.0
"""

from flask import Flask, request, jsonify
from flask_cors import CORS

# 初始化Flask应用
app = Flask(__name__)
# 允许跨域访问（允许前端所有域名访问，开发环境简化配置）
CORS(app)

# 模拟数据库：内存中存储待办事项（重启后数据丢失，仅用于演示）
todos = [
    {"id": 1, "content": "学习Flask", "completed": False},
    {"id": 2, "content": "写前端页面", "completed": False}
]
# 用于生成新待办的ID
next_id = 3

# ------------------- API接口设计 -------------------
# 1. 获取所有待办事项 - GET请求
@app.route('/api/todos', methods=['GET'])
def get_todos():
    return jsonify(todos)

# 2. 添加新待办事项 - POST请求
@app.route('/api/todos', methods=['POST'])
def add_todo():
    global next_id
    # 获取前端传递的JSON数据
    data = request.get_json()
    # 验证必要字段
    if not data or 'content' not in data:
        return jsonify({"error": "待办内容不能为空"}), 400

    # 创建新待办
    new_todo = {
        "id": next_id,
        "content": data['content'],
        "completed": False
    }
    todos.append(new_todo)
    next_id += 1
    # 返回新增的待办（状态码201表示创建成功）
    return jsonify(new_todo), 201

# 3. 删除指定待办事项 - DELETE请求
@app.route('/api/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    global todos
    # 查找并删除对应ID的待办
    todos = [todo for todo in todos if todo['id'] != todo_id]
    return jsonify({"message": "删除成功"}), 200

# 4. 更新待办状态（标记完成/未完成） - PUT请求
@app.route('/api/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    # 获取前端传递的状态
    data = request.get_json()
    # 查找对应待办
    for todo in todos:
        if todo['id'] == todo_id:
            # 更新完成状态（前端传递completed字段）
            todo['completed'] = data.get('completed', todo['completed'])
            return jsonify(todo), 200
    # 未找到对应ID的待办
    return jsonify({"error": "待办事项不存在"}), 404

# 启动应用（开发环境）
if __name__ == '__main__':
    app.run(debug=True, host="0.0.0.0", port=5000)  # debug模式便于调试