package com.hnyy.controller;

import com.hnyy.entity.FruitOrder;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.bind.annotation.CrossOrigin;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.concurrent.atomic.AtomicInteger;

// 允许所有域名跨域访问
@CrossOrigin(origins = "*")
// 标识为REST接口控制器，统一接口路径前缀
@RestController
@RequestMapping("/api/fruit")
public class FruitOrderController {
    // 内存列表：存储订单（应用重启数据丢失）
    private static List<FruitOrder> orderList = new ArrayList<>();
    // 原子整数：保证多线程下ID自增安全
    private static AtomicInteger idGenerator = new AtomicInteger(1);

    // 初始化测试数据
    static {
        FruitOrder order1 = new FruitOrder("苹果", 10);
        order1.setId(idGenerator.getAndIncrement());
        FruitOrder order2 = new FruitOrder("香蕉", 20);
        order2.setId(idGenerator.getAndIncrement());
        orderList.add(order1);
        orderList.add(order2);
    }

    // ========== 1. 查询所有订单 ==========
    @GetMapping("/orders")
    public ResponseEntity<Map<String, Object>> getAllOrders() {
        // 创建HashMap（JDK8兼容）
        Map<String, Object> result = new HashMap<>();
        try {
            result.put("code", 200);
            result.put("msg", "查询所有订单成功");
            result.put("data", orderList);
            return ResponseEntity.ok(result);
        } catch (Exception e) {
            result.put("code", 500);
            result.put("msg", "查询失败：" + e.getMessage());
            result.put("data", null);
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).body(result);
        }
    }

    // ========== 2. 查询单个订单 ==========
    @GetMapping("/orders/{id}")
    public ResponseEntity<Map<String, Object>> getOrderById(@PathVariable Integer id) {
        // 路径参数（@PathVariable）：id 必须嵌在 URL 路径里（如/orders/1），无需用 Params；
        // 查询参数（@RequestParam）：id 通过 Params 传递（如/orders?id=1），URL 路径后不加 id；
        Map<String, Object> result = new HashMap<>();
        try {
            // 查找指定ID的订单
            FruitOrder target = orderList.stream()
                    .filter(order -> order.getId().equals(id))
                    .findFirst()
                    .orElse(null);

            if (target != null) {
                result.put("code", 200);
                result.put("msg", "查询订单成功");
                result.put("data", target);
                return ResponseEntity.ok(result);
            } else {
                result.put("code", 404);
                result.put("msg", "未找到ID为" + id + "的订单");
                result.put("data", null);
                return ResponseEntity.status(HttpStatus.NOT_FOUND).body(result);
            }
        } catch (Exception e) {
            result.put("code", 500);
            result.put("msg", "查询失败：" + e.getMessage());
            result.put("data", null);
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).body(result);
        }
    }

    // ========== 3. 新增订单 ==========
    @PostMapping("/orders")
    public ResponseEntity<Map<String, Object>> addOrder(@RequestBody FruitOrder newOrder) {
        Map<String, Object> result = new HashMap<>();
        try {
            // 参数校验
            if (newOrder.getFruitName() == null || newOrder.getFruitName().isEmpty()) {
                result.put("code", 400);
                result.put("msg", "水果名称不能为空");
                result.put("data", null);
                return ResponseEntity.badRequest().body(result);
            }
            if (newOrder.getQuantity() == null || newOrder.getQuantity() <= 0) {
                result.put("code", 400);
                result.put("msg", "水果数量必须大于0");
                result.put("data", null);
                return ResponseEntity.badRequest().body(result);
            }

            // 生成ID并添加到列表
            newOrder.setId(idGenerator.getAndIncrement());
            orderList.add(newOrder);

            result.put("code", 200);
            result.put("msg", "新增订单成功");
            result.put("data", newOrder);
            return ResponseEntity.ok(result);
        } catch (Exception e) {
            result.put("code", 500);
            result.put("msg", "新增失败：" + e.getMessage());
            result.put("data", null);
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).body(result);
        }
    }

    // ========== 4. 修改订单 ==========
    @PutMapping("/orders/{id}")
    public ResponseEntity<Map<String, Object>> updateOrder(
            @PathVariable Integer id,
            @RequestBody FruitOrder updateOrder) {
        Map<String, Object> result = new HashMap<>();
        try {
            // 查找要修改的订单
            FruitOrder target = orderList.stream()
                    .filter(order -> order.getId().equals(id))
                    .findFirst()
                    .orElse(null);

            if (target == null) {
                result.put("code", 404);
                result.put("msg", "未找到ID为" + id + "的订单，修改失败");
                result.put("data", null);
                return ResponseEntity.status(HttpStatus.NOT_FOUND).body(result);
            }

            // 更新字段（仅更新非空/有效字段）
            if (updateOrder.getFruitName() != null && !updateOrder.getFruitName().isEmpty()) {
                target.setFruitName(updateOrder.getFruitName());
            }
            if (updateOrder.getQuantity() != null && updateOrder.getQuantity() > 0) {
                target.setQuantity(updateOrder.getQuantity());
            }

            result.put("code", 200);
            result.put("msg", "修改订单成功");
            result.put("data", target);
            return ResponseEntity.ok(result);
        } catch (Exception e) {
            result.put("code", 500);
            result.put("msg", "修改失败：" + e.getMessage());
            result.put("data", null);
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).body(result);
        }
    }

    // ========== 5. 删除订单 ==========
    @DeleteMapping("/orders/{id}")
    public ResponseEntity<Map<String, Object>> deleteOrder(@PathVariable Integer id) {
        Map<String, Object> result = new HashMap<>();
        try {
            // 判断订单是否存在
            boolean exists = orderList.stream().anyMatch(order -> order.getId().equals(id));
            if (!exists) {
                result.put("code", 404);
                result.put("msg", "未找到ID为" + id + "的订单，删除失败");
                result.put("data", null);
                return ResponseEntity.status(HttpStatus.NOT_FOUND).body(result);
            }

            // 删除订单
            orderList.removeIf(order -> order.getId().equals(id));
            result.put("code", 200);
            result.put("msg", "删除ID为" + id + "的订单成功");
            result.put("data", null);
            return ResponseEntity.ok(result);
        } catch (Exception e) {
            result.put("code", 500);
            result.put("msg", "删除失败：" + e.getMessage());
            result.put("data", null);
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).body(result);
        }
    }
}