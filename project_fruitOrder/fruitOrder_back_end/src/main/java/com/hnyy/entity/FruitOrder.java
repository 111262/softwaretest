package com.hnyy.entity;

// 水果订单实体类
public class FruitOrder {
    private Integer id;         // 订单ID（自增）
    private String fruitName;   // 水果名称
    private Integer quantity;   // 水果数量

    // 无参构造（Spring JSON解析需要）
    public FruitOrder() {}

    // 有参构造（新增时用）
    public FruitOrder(String fruitName, Integer quantity) {
        this.fruitName = fruitName;
        this.quantity = quantity;
    }

    // Getter和Setter（必须，否则JSON无法序列化/反序列化）
    public Integer getId() {
        return id;
    }

    public void setId(Integer id) {
        this.id = id;
    }

    public String getFruitName() {
        return fruitName;
    }

    public void setFruitName(String fruitName) {
        this.fruitName = fruitName;
    }

    public Integer getQuantity() {
        return quantity;
    }

    public void setQuantity(Integer quantity) {
        this.quantity = quantity;
    }
}

