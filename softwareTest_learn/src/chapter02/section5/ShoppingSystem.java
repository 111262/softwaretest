package chapter02.section5;

import java.util.*;
import java.util.regex.*;

public class ShoppingSystem {
    // 存储用户信息：账号 -> 密码
    private static Map<String, String> users = new HashMap<>();
    // 当前登录用户
    // 虽然在这个代码中没有被用到
    // 但是很自然地我们认为当前登录用户应该是一个全局变量
    private static String currentUser = null;
    // 支付方式及余额
    private static Map<String, Double> paymentMethods = new HashMap<>();

    // 商品数据初始化
    private static void initializeProducts(List<Product> products) {
        // 家电类
        products.add(new Product("家电", "低", "二手", "旧洗衣机", 500.0));
        products.add(new Product("家电", "低", "准新", "九成新微波炉", 800.0));
        products.add(new Product("家电", "低", "全新", "小容量电饭煲", 300.0));

        products.add(new Product("家电", "中", "二手", "旧冰箱", 1500.0));
        products.add(new Product("家电", "中", "准新", "九成新空调", 2500.0));
        products.add(new Product("家电", "中", "全新", "智能电视", 3000.0));

        products.add(new Product("家电", "高", "二手", "旧笔记本电脑", 4000.0));
        products.add(new Product("家电", "高", "准新", "九成新单反相机", 6000.0));
        products.add(new Product("家电", "高", "全新", "高端智能手机", 8000.0));

        // 服装类
        products.add(new Product("服装", "低", "二手", "旧牛仔裤", 50.0));
        products.add(new Product("服装", "低", "准新", "九成新T恤", 80.0));
        products.add(new Product("服装", "低", "全新", "基础款衬衫", 120.0));

        products.add(new Product("服装", "中", "二手", "旧夹克", 300.0));
        products.add(new Product("服装", "中", "准新", "九成新运动鞋", 450.0));
        products.add(new Product("服装", "中", "全新", "品牌连衣裙", 600.0));

        products.add(new Product("服装", "高", "二手", "旧名牌包", 2000.0));
        products.add(new Product("服装", "高", "准新", "九成新西装", 3500.0));
        products.add(new Product("服装", "高", "全新", "高端手表", 5000.0));

        // 日用类
        products.add(new Product("日用", "低", "二手", "旧书籍", 20.0));
        products.add(new Product("日用", "低", "准新", "九成新餐具", 60.0));
        products.add(new Product("日用", "低", "全新", "毛巾套装", 40.0));

        products.add(new Product("日用", "中", "二手", "旧家具", 800.0));
        products.add(new Product("日用", "中", "准新", "九成新厨具", 300.0));
        products.add(new Product("日用", "中", "全新", "床上四件套", 500.0));

        products.add(new Product("日用", "高", "二手", "旧乐器", 3000.0));
        products.add(new Product("日用", "高", "准新", "九成新健身器材", 4500.0));
        products.add(new Product("日用", "高", "全新", "智能家居套装", 6000.0));
    }

    // 初始化支付方式及余额（我们把这里的条件（够不够钱）交给了商品选择来决定）
    private static void initializePaymentMethods() {
        paymentMethods.put("微信", 1000.0);
        paymentMethods.put("支付宝", 2000.0);
        paymentMethods.put("银行卡", 5000.0);
    }

    // 用户注册
    private static void register(Scanner scanner) {
        System.out.println("=== 注册新账号 ===");

        String username;
        while (true) {
            System.out.print("请输入账号(6-10位自然数)：");
            // trim用于去除字符串前后的空白字符
            username = scanner.nextLine().trim();

            // 验证账号：6-10位自然数
            // 正则表达式regex（以后会讲）
            if (Pattern.matches("^\\d{6,10}$", username)) {
                // 用hash表users存储用户的账号密码
                // users是全局用的：声明在ShoppingSystem类的最前面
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

    // 用户登录
    private static boolean login(Scanner scanner) {
        System.out.println("=== 用户登录 ===");
        System.out.print("请输入账号：");
        String username = scanner.nextLine().trim();
        System.out.print("请输入密码：");
        String password = scanner.nextLine().trim();

        if (users.containsKey(username) && users.get(username).equals(password)) {
            currentUser = username;
            System.out.println("登录成功！欢迎回来，" + username + "！");
            return true;
        } else {
            System.out.println("账号或密码错误，登录失败！");
            return false;
        }
    }

    // 选择商品
    private static Product selectProduct(Scanner scanner, List<Product> products) {
        System.out.println("\n=== 商品选择 ===");

        // 选择类型
        String type;
        while (true) {
            System.out.println("请选择商品类型：1-家电，2-服装，3-日用");
            String input = scanner.nextLine().trim();
            switch (input) {
                case "1":
                    type = "家电";
                    break;
                case "2":
                    type = "服装";
                    break;
                case "3":
                    type = "日用";
                    break;
                default:
                    System.out.println("输入错误，请重新选择！");
                    continue;
            }
            break;
        }

        // 选择价格
        String priceLevel;
        while (true) {
            System.out.println("请选择价格档次：1-低，2-中，3-高");
            String input = scanner.nextLine().trim();
            switch (input) {
                case "1":
                    priceLevel = "低";
                    break;
                case "2":
                    priceLevel = "中";
                    break;
                case "3":
                    priceLevel = "高";
                    break;
                default:
                    System.out.println("输入错误，请重新选择！");
                    continue;
            }
            break;
        }

        // 选择新旧程度
        String condition;
        while (true) {
            System.out.println("请选择新旧程度：1-二手，2-准新，3-全新");
            String input = scanner.nextLine().trim();
            switch (input) {
                case "1":
                    condition = "二手";
                    break;
                case "2":
                    condition = "准新";
                    break;
                case "3":
                    condition = "全新";
                    break;
                default:
                    System.out.println("输入错误，请重新选择！");
                    continue;
            }
            break;
        }

        // 查找匹配的商品
        for (Product product : products) {
            if (product.getType().equals(type) &&
                    product.getPriceLevel().equals(priceLevel) &&
                    product.getCondition().equals(condition)) {
                System.out.println("\n您选择的商品是：" + product.getName() + "，价格：" + product.getPrice() + "元");
                return product;
            }
        }

        // 理论上不会走到这里，因为我们确保了有27个商品覆盖所有组合
        System.out.println("未找到匹配的商品！");
        return null;
    }

    // 支付功能
    private static boolean pay(Scanner scanner, Product product) {
        if (product == null) {
            return false;
        }

        System.out.println("\n=== 支付中心 ===");
        System.out.println("商品价格：" + product.getPrice() + "元");
        System.out.println("当前各支付方式余额：");
        System.out.println("微信：" + paymentMethods.get("微信") + "元");
        System.out.println("支付宝：" + paymentMethods.get("支付宝") + "元");
        System.out.println("银行卡：" + paymentMethods.get("银行卡") + "元");

        // 检查是否有足够余额的支付方式
        List<String> availableMethods = new ArrayList<>();
        for (Map.Entry<String, Double> entry : paymentMethods.entrySet()) {
            if (entry.getValue() >= product.getPrice()) {
                availableMethods.add(entry.getKey());
            }
        }

        if (availableMethods.isEmpty()) {
            System.out.println("所有支付方式余额都不足，支付失败！");
            return false;
        }

        // 选择支付方式
        System.out.println("\n请选择支付方式：");
        for (int i = 0; i < availableMethods.size(); i++) {
            System.out.println((i + 1) + "-" + availableMethods.get(i));
        }

        String input;
        int choice;
        while (true) {
            input = scanner.nextLine().trim();
            try {
                choice = Integer.parseInt(input) - 1;
                if (choice >= 0 && choice < availableMethods.size()) {
                    break;
                }
            } catch (NumberFormatException e) {
                // 数字格式错误
            }
            System.out.println("输入错误，请重新选择！");
        }

        // 执行支付
        String method = availableMethods.get(choice);
        double newBalance = paymentMethods.get(method) - product.getPrice();
        // 细节：更新了paymentMethod里面的余额
        paymentMethods.put(method, newBalance);

        System.out.println("支付成功！您使用" + method + "支付了" + product.getPrice() + "元");
        System.out.println(method + "剩余余额：" + newBalance + "元");
        return true;
    }

    public static void main(String[] args) {
        // 为了不重复定义scanner，在这里定义
        Scanner scanner = new Scanner(System.in);

        // 初始化数据（商品）
        List<Product> products = new ArrayList<>();
        initializeProducts(products);

        // 初始化支付方式及余额：这里为了方便写死了余额
        initializePaymentMethods();

        System.out.println("欢迎使用简易购物系统！");

        // 用户注册
        while (true) {
            register(scanner);
            System.out.print("是否继续注册其他账号？(y/n)：");
            String continueReg = scanner.nextLine().trim().toLowerCase();
            if (!continueReg.equals("y")) {
                break;
            }
        }

        // 用户登录
        while (true) {
            // 登录成功就退出循环
            if (login(scanner)) {
                break;
            }
            // 如果登录失败
            System.out.print("是否重新登录？(y/n)：");
            String continueLogin = scanner.nextLine().trim().toLowerCase();
            if (!continueLogin.equals("y")) {
                System.out.println("谢谢使用，再见！");
                scanner.close();
                return;
            }
        }

        // 商品选择
        Product selectedProduct = selectProduct(scanner, products);

        // 商品支付
        pay(scanner, selectedProduct);

        System.out.println("\n谢谢使用，再见！");
        scanner.close();
    }

    // 商品类
    static class Product {
        private String type;        // 类型：家电、服装、日用
        private String priceLevel;  // 价格档次：低、中、高
        private String condition;   // 新旧程度：二手、准新、全新
        private String name;        // 商品名称
        private double price;       // 商品价格

        public Product(String type, String priceLevel, String condition, String name, double price) {
            this.type = type;
            this.priceLevel = priceLevel;
            this.condition = condition;
            this.name = name;
            this.price = price;
        }

        public String getType() {
            return type;
        }

        public String getPriceLevel() {
            return priceLevel;
        }

        public String getCondition() {
            return condition;
        }

        public String getName() {
            return name;
        }

        public double getPrice() {
            return price;
        }
    }
}
