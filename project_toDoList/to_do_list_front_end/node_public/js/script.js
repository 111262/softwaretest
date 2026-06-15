// 后端API基础地址
const API_BASE_URL = 'http://127.0.0.1:5000/api';

// 页面加载完成后初始化
document.addEventListener('DOMContentLoaded', () => {
    // 加载所有待办事项
    loadTodos();
    // 绑定添加按钮的点击事件
    document.getElementById('add-btn').addEventListener('click', addTodo);
    // 绑定输入框的回车事件（按回车也能添加）
    document.getElementById('todo-input').addEventListener('keypress', (e) => {
        if (e.key === 'Enter') addTodo();
    });
});

// 1. 加载所有待办事项
async function loadTodos() {
    try {
        const response = await fetch(`${API_BASE_URL}/todos`);
        const todos = await response.json();
        // 渲染到页面
        renderTodos(todos);
    } catch (error) {
        alert('加载待办事项失败：' + error.message);
    }
}

// 2. 渲染待办事项到页面
function renderTodos(todos) {
    const todoList = document.getElementById('todo-list');
    // 清空现有列表
    todoList.innerHTML = '';
    // 遍历生成每个待办项
    todos.forEach(todo => {
        const li = document.createElement('li');
        li.className = `todo-item ${todo.completed ? 'completed' : ''}`;
        li.dataset.id = todo.id;

        // 待办内容（点击切换完成状态）
        const contentSpan = document.createElement('span');
        contentSpan.className = 'todo-content';
        contentSpan.textContent = todo.content;
        contentSpan.addEventListener('click', () => toggleTodoStatus(todo.id));

        // 删除按钮
        const deleteBtn = document.createElement('button');
        deleteBtn.className = 'delete-btn';
        deleteBtn.textContent = '删除';
        deleteBtn.addEventListener('click', () => deleteTodo(todo.id));

        // 组装元素
        li.appendChild(contentSpan);
        li.appendChild(deleteBtn);
        todoList.appendChild(li);
    });
}

// 3. 添加新待办事项
async function addTodo() {
    const input = document.getElementById('todo-input');
    const content = input.value.trim();
    // 验证输入
    if (!content) {
        alert('请输入待办内容！');
        return;
    }

    try {
        // 发送POST请求添加待办
        const response = await fetch(`${API_BASE_URL}/todos`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ content })
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || '添加失败');
        }

        // 清空输入框，重新加载列表
        input.value = '';
        loadTodos();
    } catch (error) {
        alert('添加待办失败：' + error.message);
    }
}

// 4. 删除指定待办事项
async function deleteTodo(todoId) {
    if (!confirm('确定要删除这个待办吗？')) return;

    try {
        await fetch(`${API_BASE_URL}/todos/${todoId}`, {
            method: 'DELETE'
        });
        // 重新加载列表
        loadTodos();
    } catch (error) {
        alert('删除待办失败：' + error.message);
    }
}

// 5. 切换待办完成状态
async function toggleTodoStatus(todoId) {
    // 先找到当前待办的状态
    const todoItem = document.querySelector(`.todo-item[data-id="${todoId}"]`);
    const isCompleted = todoItem.classList.contains('completed');

    try {
        // 发送PUT请求更新状态
        await fetch(`${API_BASE_URL}/todos/${todoId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ completed: !isCompleted })
        });
        // 重新加载列表
        loadTodos();
    } catch (error) {
        alert('更新待办状态失败：' + error.message);
    }
}