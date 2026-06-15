# 5.2、搭建性能测试环境

## 5.2.1、安装配置JDK

### 1、安装JDK

![.pic/img.png](pic/img.png)

![.pic/img_1.png](pic/img_1.png)

![.pic/img_2.png](pic/img_2.png)

![.pic/img_3.png](pic/img_3.png)

![.pic/img_4.png](pic/img_4.png)

### 2、配置环境变量

![.pic/img_5.png](pic/img_5.png)

![.pic/img_6.png](pic/img_6.png)

![.pic/img_7.png](pic/img_7.png)

## 5.2.2、安装JMeter

![.pic/img_8.png](pic/img_8.png)

![.pic/img_9.png](pic/img_9.png)

![.pic/img_10.png](pic/img_10.png)

# 5.3、第一个JMeter测试

## 1、添加测试计划

![.pic/img_11.png](pic/img_11.png)

ctrl+s

![.pic/img_12.png](pic/img_12.png)

## 2、添加线程组

![.pic/img_13.png](pic/img_13.png)

![.pic/img_14.png](pic/img_14.png)

## 3、添加HTTP请求

![.pic/img_15.png](pic/img_15.png)

![.pic/img_16.png](pic/img_16.png)

## 4、添加察看结果树

![.pic/img_17.png](pic/img_17.png)

![.pic/img_18.png](pic/img_18.png)

## 5、执行测试

![.pic/img_19.png](pic/img_19.png)

![.pic/img_20.png](pic/img_20.png)

乱码怎么解决？

# 5.4、JMeter的核心组件

## 5.4.1、取样器

#### POST

![.pic/img_21.png](pic/img_21.png)

![.pic/img_22.png](pic/img_22.png)

![.pic/img_23.png](pic/img_23.png)

#### GET

![.pic/img_24.png](pic/img_24.png)

![.pic/img_25.png](pic/img_25.png)

![.pic/img_26.png](pic/img_26.png)

## 5.4.2、监听器

### 1、察看结果树

解决之前的乱码问题

修改文件jmeter.properties

![.pic/img_27.png](pic/img_27.png)

重启JMeter

![.pic/img_28.png](pic/img_28.png)

### 2、聚合报告

![.pic/img_29.png](pic/img_29.png)

![.pic/img_30.png](pic/img_30.png)

时间1

![.pic/img_31.png](pic/img_31.png)

时间2

![.pic/img_32.png](pic/img_32.png)

时间3

![.pic/img_33.png](pic/img_33.png)

## 5.4.3、配置元件

### 1、用户定义的变量

![.pic/img_34.png](pic/img_34.png)

![.pic/img_35.png](pic/img_35.png)

![.pic/img_36.png](pic/img_36.png)

![.pic/img_37.png](pic/img_37.png)

### 2、HTTP信息头管理器

![.pic/img_38.png](pic/img_38.png)

![.pic/img_39.png](pic/img_39.png)

![.pic/img_40.png](pic/img_40.png)

### 3、HTTP请求默认值

![.pic/img_41.png](pic/img_41.png)

![.pic/img_42.png](pic/img_42.png)

![.pic/img_43.png](pic/img_43.png)

![.pic/img_44.png](pic/img_44.png)

![.pic/img_45.png](pic/img_45.png)

![.pic/img_46.png](pic/img_46.png)

### 4、CSV数据文件设置

方式1

![.pic/img_47.png](pic/img_47.png)

![.pic/img_48.png](pic/img_48.png)

![.pic/img_49.png](pic/img_49.png)

![.pic/img_50.png](pic/img_50.png)

方式2

![.pic/img_51.png](pic/img_51.png)

![.pic/img_52.png](pic/img_52.png)

![.pic/img_53.png](pic/img_53.png)

方式3

![.pic/img_54.png](pic/img_54.png)

![.pic/img_55.png](pic/img_55.png)

![.pic/img_56.png](pic/img_56.png)

![.pic/img_57.png](pic/img_57.png)

![.pic/img_58.png](pic/img_58.png)

### 5、计数器

![.pic/img_59.png](pic/img_59.png)

![.pic/img_60.png](pic/img_60.png)

![.pic/img_61.png](pic/img_61.png)

![.pic/img_62.png](pic/img_62.png)

![.pic/img_63.png](pic/img_63.png)

## 5.4.4、断言

### 1、响应断言

![.pic/img_64.png](pic/img_64.png)

![.pic/img_65.png](pic/img_65.png)

![.pic/img_66.png](pic/img_66.png)

![.pic/img_67.png](pic/img_67.png)

### 2、JSON断言

![.pic/img_68.png](pic/img_68.png)

![.pic/img_69.png](pic/img_69.png)

![.pic/img_70.png](pic/img_70.png)

### 3、断言持续时间

![.pic/img_71.png](pic/img_71.png)

![.pic/img_72.png](pic/img_72.png)

## 5.4.5、前置处理器

![.pic/img_73.png](pic/img_73.png)

![.pic/img_74.png](pic/img_74.png)

![.pic/img_75.png](pic/img_75.png)

![.pic/img_76.png](pic/img_76.png)

## 5.4.6、后置处理器

### 1、正则表达式提取器

规则表达式

a. 匹配 aa、ab、ac、。。。

![.pic/img_77.png](pic/img_77.png)

![.pic/img_78.png](pic/img_78.png)

![.pic/img_79.png](pic/img_79.png)

![.pic/img_80.png](pic/img_80.png)

![.pic/img_81.png](pic/img_81.png)

### 2、XPath提取器

![.pic/img_82.png](pic/img_82.png)

![.pic/img_83.png](pic/img_83.png)

### 3、JSON提取器

![.pic/img_84.png](pic/img_84.png)

![.pic/img_85.png](pic/img_85.png)

![.pic/img_86.png](pic/img_86.png)

![.pic/img_87.png](pic/img_87.png)

## 5.4.7 逻辑控制器

### 1、如果（If）控制器

![.pic/img_88.png](pic/img_88.png)

![.pic/img_89.png](pic/img_89.png)

![.pic/img_90.png](pic/img_90.png)

### 2、循环控制器

![.pic/img_91.png](pic/img_91.png)

![.pic/img_92.png](pic/img_92.png)

### 3、ForEach控制器

![.pic/img_93.png](pic/img_93.png)

![.pic/img_94.png](pic/img_94.png)

![.pic/img_95.png](pic/img_95.png)

![.pic/img_96.png](pic/img_96.png)




















