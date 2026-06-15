# HTTP

## URL

* protocol://hostname:port/path?parameters?query&fragment
  * protocol：数据传输协议，常见的协议有HTTP、HTTPS、FTP等
  * hostname：主机名，IP地址或者域名（域名服务器会把域名转化为IP）
  * port：端口，如果省略端口将会采用默认端口
  * path：资源路径，使用“/”分隔
  * parameters：表示参数，用于指定查询参数，使用“?”与资源路径分隔，多个参数之间用“&”分隔
  * query：
  * fragment：
* 举例：
  * http://www.example.com:80/index.html?id=001&page=1

## HTTP 请求

* HTTP请求：请求行 + 请求头 + 请求体
  * 请求行：请求方法 空格 URL 空格 协议版本
    * 常用请求方法：GET、POST、PUT、DELETE
  * 请求头：请求头是客户端向服务器发送的附加信息，请求头由键值对组成，请求头用来修饰请求体
    * 常见请求头字段：Host、User-Agent、Accept、Content-type、。。。
  * 请求体：请求体是客户端发送请求时携带的参数
    * 常见数据类型：text/html、text/plain、application/JSON、。。。
* 举例：
  * ![.pic/img.png](pic/img.png)

## HTTP 响应

* HTTP响应：状态行 + 响应头 + 响应体
  * 状态行：协议版本 空格 状态码 空格 状态码描述
    * 常见状态码：
      * 200：客户请求成功
      * 400：语法错误
      * 403：拒绝服务
      * 404：资源不存在
      * 500：服务器错误
  * 响应头：键值对
    * 常见响应头字段：Server、Content-Type
  * 响应体：响应体的内容类型由响应头中的Content-Type指定
    * 没有什么要说的
* 举例：
  * ![.pic/img_1.png](pic/img_1.png)

# Postman

Postman可以被替代，所以不用太在意

使用Postman：GET http://www.baidu.com 请求行的协议版本在Settings中

![.pic/img_2.png](pic/img_2.png)

## Test

![.pic/img_3.png](pic/img_3.png)