package com.hnyy;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

// 注解扫描范围：当前包及子包
@SpringBootApplication
public class FruitOrderApplication {
    public static void main(String[] args) {
        // 启动Spring Boot应用
        SpringApplication.run(FruitOrderApplication.class, args);
    }
}