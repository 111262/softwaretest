package chapter02.section5;

import java.util.*;

// 思考：
// 也可以把家电的名字（例如“旧洗衣机”）
// 放入到一个3*3*3的立方矩阵中
// 这样更方便实现筛选功能（也可以说是查找功能）
// 然后再建立一个Map存放家电的价格（例如{"旧洗衣机":500.0,"九成新微波炉":800.0}）

public class SelectProduct {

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

    // 选择商品
    private static Product selectProduct(Scanner scanner, List<Product> products) {
        System.out.println("\n=== 商品选择 ===");
        // 选择类型
        String type;
        while (true) {
            System.out.println("请选择商品类型：1-家电，2-服装，3-日用");
            String input = scanner.nextLine().trim();
            switch (input) {
                case "1": type = "家电";break;
                case "2": type = "服装";break;
                case "3": type = "日用";break;
                default: System.out.println("输入错误，请重新选择！");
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
                case "1": priceLevel = "低";break;
                case "2": priceLevel = "中";break;
                case "3": priceLevel = "高";break;
                default: System.out.println("输入错误，请重新选择！");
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
                case "1": condition = "二手";break;
                case "2": condition = "准新";break;
                case "3": condition = "全新";break;
                default: System.out.println("输入错误，请重新选择！");
                continue;
            }
            break;
        }
        // 查找匹配的商品（核心逻辑）
        for (Product product : products) {
            if (product.getType().equals(type) &&
                    product.getPriceLevel().equals(priceLevel) &&
                    product.getCondition().equals(condition)) {
                System.out.println("\n您选择的商品是：" + product.getName() + "，价格：" + product.getPrice() + "元");
                return product;
            }
        }
        return null;
    }

    public static void main(String[] args) {
        // 为了不重复定义scanner，在这里定义
        Scanner scanner = new Scanner(System.in);

        // 初始化数据（商品）
        // Product需要用一个类表示
        List<Product> products = new ArrayList<>();
        // 初始化商品类的列表
        initializeProducts(products);

        // 商品选择（核心逻辑）
        // 虽然selectedProduct在这个代码中没有用到
        // 但是我们很自然地想到应该把选择的商品暂存起来
        Product selectedProduct = selectProduct(scanner, products);

        scanner.close();
    }

    // 商品类
    // 为什么一定要用这种方式，为了方便对接数据库
    static class Product {
        // 选择属性右键Generate可以生成构造函数和Getter和Setter
        private String type;        // 类型：家电、服装、日用
        private String priceLevel;  // 价格档次：低、中、高
        private String condition;   // 新旧程度：二手、准新、全新
        private String name;        // 商品名称
        private double price;       // 商品价格
        // 构造函数
        public Product(String type, String priceLevel,
                       String condition, String name, double price) {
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
