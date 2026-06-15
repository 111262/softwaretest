package chapter02.section5;

import java.util.*;
import java.util.regex.*;

public class Register {
    // 存储用户信息：账号 -> 密码
    private static Map<String, String> users = new HashMap<>();

    // 用户注册
    private static void register(Scanner scanner) {
        System.out.println("=== 注册新账号 ===");

        // 为了不重复定义username，定义在循环外
        String username;
        while (true) {
            System.out.print("请输入账号(6-10位自然数)：");
            // trim用于去除字符串前后的空白字符
            username = scanner.nextLine().trim();

            // 验证账号：6-10位自然数
            // 正则表达式regex（以后会讲）
            if (Pattern.matches("^\\d{6,10}$", username)) {
                // 用hash表users存储用户的账号密码
                // users是全局用的，所以声明为ShoppingSystem类的静态属性
                if (users.containsKey(username)) {
                    System.out.println("该账号已存在，请重新输入！");
                } else {
                    break;
                }
            } else {
                System.out.println("账号格式错误！必须是6-10位自然数，请重新输入！");
            }
        }

        String password;
        while (true) {
            System.out.print("请输入密码(6-12位，包含字母、数字和特殊字符)：");
            password = scanner.nextLine().trim();

            // 验证密码：6-12位，包含字母、数字和特殊字符
            if (password.length() >= 6 && password.length() <= 12 &&
                    Pattern.compile("[A-Za-z]").matcher(password).find() &&
                    Pattern.compile("[0-9]").matcher(password).find() &&
                    Pattern.compile("[^A-Za-z0-9]").matcher(password).find()) {
                break;
            } else {
                System.out.println("密码格式错误！必须是6-12位，包含字母、数字和特殊字符，请重新输入！");
            }
        }

        users.put(username, password);
        System.out.println("注册成功！您的账号是：" + username);
    }

    public static void main(String[] args) {
        // 为了不重复定义scanner，定义在循环外
        Scanner scanner = new Scanner(System.in);

        // 用户注册
        while (true) {
            register(scanner);
            System.out.print("是否继续注册其他账号？(y/n)：");
            String continueReg = scanner.nextLine().trim().toLowerCase();
            if (!continueReg.equals("y")) {
                break;
            }
        }

        scanner.close();
    }
}
