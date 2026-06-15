package chapter02.section5;

import java.util.*;

public class Pay {
    // 支付方式及余额
    private static Map<String, Double> paymentMethods = new HashMap<>();

    // 初始化支付方式及余额
    private static void initializePaymentMethods(Scanner scanner) {
        System.out.println("初始化支付方式及余额");
        System.out.print("微信余额：");
        double wechat = scanner.nextDouble();
        paymentMethods.put("微信", wechat);
        System.out.print("支付宝余额：");
        double alipay = scanner.nextDouble();
        paymentMethods.put("支付宝", alipay);
        System.out.print("银行卡余额：");
        double bank = scanner.nextDouble();
        paymentMethods.put("银行卡", bank);
        // 吸收换行符，没有这个会给scanner后面带来错误输入
        scanner.nextLine();
    }

    // 支付功能
    private static void pay(Scanner scanner, double productPrice) {

        System.out.println("\n=== 支付中心 ===");

//        // 为了向学生演示，简化了一些显示内容
//        System.out.println("当前各支付方式余额：");
//        System.out.println("微信：" + paymentMethods.get("微信") + "元");
//        System.out.println("支付宝：" + paymentMethods.get("支付宝") + "元");
//        System.out.println("银行卡：" + paymentMethods.get("银行卡") + "元");

        // 检查是否有足够余额的支付方式
        List<String> availableMethods = new ArrayList<>();
        for (Map.Entry<String, Double> entry : paymentMethods.entrySet()) {
            if (entry.getValue() >= productPrice) {
                availableMethods.add(entry.getKey());
            }
        }

        if (availableMethods.isEmpty()) {
            System.out.println("所有支付方式余额都不足，支付失败！");
            return;
        }else{
            System.out.println("\n支付可以成功");
        }

//        // 这里已经可以确定能够成功
//        // 但是
//        // 现实中肯定会让你选择具体的支付方式进行支付操作
//        System.out.println("请选择支付方式：");
//        // 显示可以支付的方式以供选择
//        for (int i = 0; i < availableMethods.size(); i++) {
//            System.out.println((i + 1) + "-" + availableMethods.get(i));
//        }
//        // 选择支付方式
//        String input;
//        int choice;
//        while (true) {
//            input = scanner.nextLine().trim();
//            try {
//                choice = Integer.parseInt(input) - 1;
//                if (choice >= 0 && choice < availableMethods.size()) {
//                    break;
//                }
//            } catch (NumberFormatException e) {
//                // 数字格式错误
//            }
//            System.out.println("输入错误，请重新选择！");
//        }
//        // 执行支付
//        String method = availableMethods.get(choice);
//        double newBalance = paymentMethods.get(method) - productPrice;
//        paymentMethods.put(method, newBalance);
//        System.out.println("支付成功！您使用" + method + "支付了" + productPrice + "元");
//        System.out.println(method + "剩余余额：" + newBalance + "元");
    }

    public static void main(String[] args) {
        // 为了不重复定义scanner，在这里定义
        Scanner scanner = new Scanner(System.in);

        System.out.println("这里为了不让商品成为条件而写死了商品价格");
        double productPrice = 1000.0;
        System.out.println("商品价格：" + productPrice + "元");

        // 初始化支付方式及余额
        initializePaymentMethods(scanner);

        // 商品支付
        pay(scanner, productPrice);

        System.out.println("\n谢谢使用，再见！");
        scanner.close();
    }
}
