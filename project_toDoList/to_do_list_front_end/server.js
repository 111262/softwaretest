// 1. 引入express框架
const express = require('express');

// 2. 创建express应用实例
const app = express();

// 3. 定义服务器端口（可自定义，如3000、8080等）
const port = 3000;

// 4. 配置静态文件目录：将node_public文件夹设为静态资源根目录
// 这样访问 http://localhost:3000/index.html 就会对应 node_public/index.html
app.use(express.static('node_public'));

// 5. 启动服务器，监听指定端口
app.listen(port, () => {
  // 服务器启动成功后执行的回调
  console.log(`前端服务器已启动！请访问：http://localhost:${port}`);
  console.log(`如果端口被占用，可修改server.js中的port变量（比如改成8080）`);
});