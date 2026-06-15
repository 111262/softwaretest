-- 创建数据库

CREATE DATABASE IF NOT EXISTS student_course_system
DEFAULT CHARACTER SET utf8mb4
DEFAULT COLLATE utf8mb4_unicode_ci;

USE student_course_system;  # 切换到该数据库

-- 创建表

-- 1. 学生表
CREATE TABLE IF NOT EXISTS students (
    id INT PRIMARY KEY AUTO_INCREMENT COMMENT '学生主键ID',
    student_id VARCHAR(20) NOT NULL UNIQUE COMMENT '学号（唯一）',
    name VARCHAR(50) NOT NULL COMMENT '学生姓名',
    gender ENUM('男','女','未知') DEFAULT '未知' COMMENT '性别',
    age TINYINT UNSIGNED COMMENT '年龄',
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间'
) COMMENT '学生信息表';

-- 2. 教师表
CREATE TABLE IF NOT EXISTS teachers (
    id INT PRIMARY KEY AUTO_INCREMENT COMMENT '教师主键ID',
    teacher_id VARCHAR(20) NOT NULL UNIQUE COMMENT '教师编号（唯一）',
    name VARCHAR(50) NOT NULL COMMENT '教师姓名',
    subject VARCHAR(50) COMMENT '所教科目',
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间'
) COMMENT '教师信息表';

-- 3. 课程表（关联教师表）
CREATE TABLE IF NOT EXISTS courses (
    id INT PRIMARY KEY AUTO_INCREMENT COMMENT '课程主键ID',
    course_id VARCHAR(20) NOT NULL UNIQUE COMMENT '课程编号（唯一）',
    name VARCHAR(100) NOT NULL COMMENT '课程名称',
    teacher_id INT COMMENT '授课教师ID（外键）',
    credit TINYINT UNSIGNED DEFAULT 2 COMMENT '学分',
    capacity INT UNSIGNED DEFAULT 50 COMMENT '选课容量',
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    FOREIGN KEY (teacher_id) REFERENCES teachers(id) ON DELETE SET NULL  # 教师没了，课程不能删除，课程的教师设为NULL
) COMMENT '课程信息表';

-- 4. 选课记录表（关联学生&课程，避免重复选课）
CREATE TABLE IF NOT EXISTS student_courses (
    id INT PRIMARY KEY AUTO_INCREMENT COMMENT '选课记录ID',
    student_id INT NOT NULL COMMENT '学生ID（外键）',
    course_id INT NOT NULL COMMENT '课程ID（外键）',
    select_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '选课时间',
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,  # 学生没了，选课记录也要删除
    FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE,  # 课程没了，选课记录也要删除
    UNIQUE KEY unique_student_course (student_id, course_id)  # 防止重复选课
) COMMENT '学生选课记录表';

-- 插入数据

-- 插入教师数据
INSERT INTO teachers (teacher_id, name, subject) VALUES
('T001', '张老师', '计算机科学'),
('T002', '李老师', '高等数学'),
('T003', '王老师', '英语');

-- 插入学生数据
INSERT INTO students (student_id, name, gender, age) VALUES
('S001', '小明', '男', 20),
('S002', '小红', '女', 19),
('S003', '小刚', '男', 21);

-- 插入课程数据
INSERT INTO courses (course_id, name, teacher_id, credit, capacity) VALUES
('C001', 'Python编程', 1, 3, 40),
('C002', '微积分', 2, 4, 50),
('C003', '大学英语四级', 3, 2, 60);

-- 插入初始选课记录
INSERT INTO student_courses (student_id, course_id) VALUES
(1, 1),  -- 小明选了Python编程
(2, 3);  -- 小红选了大学英语四级