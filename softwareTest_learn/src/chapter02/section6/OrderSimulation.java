package chapter02.section6;

import java.util.Scanner;

// 订单状态枚举
enum OrderStatus {
    PENDING_PAYMENT("待支付"),
    PENDING_SHIPMENT("待发货"),
    PENDING_RECEIPT("待收货"),
    AFTER_SALES("售后"),
    RETURNED("已退货"),
    CANCELLED("订单取消"),
    COMPLETED("订单完成");

    private final String description;

    OrderStatus(String description) {
        this.description = description;
    }

    @Override
    public String toString() {
        return description;
    }
}

// 买家类
class Buyer {
    private double balance;

    public Buyer(double balance) {
        this.balance = balance;
    }

    public double getBalance() {
        return balance;
    }

    public void setBalance(double balance) {
        this.balance = balance;
    }

    // 提交订单
    public Order submitOrder() {
        return new Order();
    }

    // 支付订单
    public boolean payOrder(Order order, double amount) {
        if (order.getStatus() != OrderStatus.PENDING_PAYMENT) {
            System.out.println("只有待支付的订单可以进行支付操作");
            return false;
        }

        if (balance >= amount) {
            balance -= amount;
            order.setStatus(OrderStatus.PENDING_SHIPMENT);
            System.out.println("支付成功，订单状态变为待发货");
            return true;
        } else {
            order.setStatus(OrderStatus.CANCELLED);
            System.out.println("余额不足，支付失败，订单已取消");
            return false;
        }
    }

    // 申请退货
    public boolean applyReturn(Order order) {
        OrderStatus status = order.getStatus();
        if (status == OrderStatus.PENDING_SHIPMENT || status == OrderStatus.PENDING_RECEIPT) {
            order.setStatus(OrderStatus.AFTER_SALES);
            System.out.println("退货申请已提交，订单状态变为售后");
            return true;
        } else {
            System.out.println("只有待发货和待收货状态的订单可以申请退货");
            return false;
        }
    }

    // 取消退货申请
    public boolean cancelReturn(Order order) {
        if (order.getStatus() == OrderStatus.AFTER_SALES) {
            // 回到申请退货前的状态（这里根据实际业务场景优化，记录原状态）
            // 简化处理：如果是从待发货进入售后，则退回待发货；如果是从待收货进入，则退回待收货
            // 实际应用中应在申请退货时记录原状态
            order.setStatus(OrderStatus.PENDING_SHIPMENT);
            System.out.println("退货申请已取消，订单状态变回待发货");
            return true;
        } else {
            System.out.println("只有售后状态的订单可以取消退货申请");
            return false;
        }
    }

    // 确认收货
    public boolean confirmReceipt(Order order) {
        if (order.getStatus() == OrderStatus.PENDING_RECEIPT) {
            order.setStatus(OrderStatus.COMPLETED);
            System.out.println("已确认收货，订单完成");
            return true;
        } else {
            System.out.println("只有待收货状态的订单可以确认收货");
            return false;
        }
    }
}

// 商家类
class Merchant {
    // 同意退货
    public boolean agreeReturn(Order order) {
        if (order.getStatus() == OrderStatus.AFTER_SALES) {
            order.setStatus(OrderStatus.RETURNED);
            System.out.println("商家已同意退货，订单状态变为已退货");
            return true;
        } else {
            System.out.println("只有售后状态的订单可以同意退货");
            return false;
        }
    }

    // 新增：发货操作
    public boolean shipOrder(Order order) {
        if (order.getStatus() == OrderStatus.PENDING_SHIPMENT) {
            order.setStatus(OrderStatus.PENDING_RECEIPT);
            System.out.println("商家已发货，订单状态变为待收货");
            return true;
        } else {
            System.out.println("只有待发货状态的订单可以进行发货操作");
            return false;
        }
    }
}

// 订单类
class Order {
    private OrderStatus status;

    public Order() {
        this.status = OrderStatus.PENDING_PAYMENT;
    }

    public OrderStatus getStatus() {
        return status;
    }

    public void setStatus(OrderStatus status) {
        this.status = status;
    }
}

public class OrderSimulation {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        // 初始化买家，设置初始余额
        System.out.print("请输入买家初始余额: ");
        double initialBalance = scanner.nextDouble();
        Buyer buyer = new Buyer(initialBalance);

        // 初始化商家
        Merchant merchant = new Merchant();

        // 买家提交订单
        System.out.println("买家提交了一个新订单");
        Order order = buyer.submitOrder();

        // 订单金额固定为100（可以根据需要修改）
        final double orderAmount = 100;
        System.out.println("订单金额为: " + orderAmount);

        // 模拟过程
        while (order.getStatus() != OrderStatus.COMPLETED) {
            System.out.println("\n===== 当前订单状态: " + order.getStatus() + " =====");
            System.out.println("买家当前余额: " + buyer.getBalance());

            // 买家操作
            System.out.println("\n买家请选择操作:");
            System.out.println("1. 支付订单 (" + orderAmount + ")");
            System.out.println("2. 申请退货");
            System.out.println("3. 取消退货申请");
            System.out.println("4. 确认收货");
            System.out.println("0. 什么都不做");
            System.out.print("请选择: ");
            int buyerChoice = scanner.nextInt();

            // 执行买家操作
            switch (buyerChoice) {
                case 1:
                    buyer.payOrder(order, orderAmount);
                    break;
                case 2:
                    buyer.applyReturn(order);
                    break;
                case 3:
                    buyer.cancelReturn(order);
                    break;
                case 4:
                    buyer.confirmReceipt(order);
                    break;
                case 0:
                    System.out.println("买家选择什么都不做");
                    break;
                default:
                    System.out.println("无效选择，买家什么都没做");
            }

            // 如果订单已经完成，不需要商家操作
            if (order.getStatus() == OrderStatus.COMPLETED) {
                break;
            }

            // 商家操作（增加发货选项）
            System.out.println("\n商家请选择操作:");
            System.out.println("1. 同意退货");
            System.out.println("2. 发货");  // 新增发货选项
            System.out.println("0. 什么都不做");
            System.out.print("请选择: ");
            int merchantChoice = scanner.nextInt();

            // 执行商家操作
            switch (merchantChoice) {
                case 1:
                    merchant.agreeReturn(order);
                    break;
                case 2:  // 处理发货操作
                    merchant.shipOrder(order);
                    break;
                case 0:
                    System.out.println("商家选择什么都不做");
                    break;
                default:
                    System.out.println("无效选择，商家什么都没做");
            }

            // 检查是否需要自动更新状态
            if (order.getStatus() == OrderStatus.RETURNED) {
                order.setStatus(OrderStatus.COMPLETED);
                System.out.println("已退货状态自动更新为订单完成");
            }
        }

        System.out.println("\n===== 订单最终状态: " + order.getStatus() + " =====");
        System.out.println("模拟结束");
        scanner.close();
    }
}
