package chapter03.section01;

import java.util.Scanner;

public class LeapYearCheck {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        // 1. 输入要判断的年份
        System.out.print("请输入一个年份：");
        int year = scanner.nextInt();
        // 2. 定义一个变量标记是否为闰年，默认先设为false
        boolean isLeapYear = false;
        // 3. 第一步判断：年份是否能被4整除
        // 如果不能被4整除，直接不是闰年（后续条件不用判断）
        if (year % 4 == 0) {
            // 4. 第二步判断：能被4整除的前提下，是否能被100整除
            if (year % 100 == 0) {
                // 5. 第三步判断：能被100整除的前提下，是否能被400整除
                // 能被400整除 → 是闰年；否则不是
                if (year % 400 == 0) {
                    isLeapYear = true;
                } else {
                    isLeapYear = false;
                }
            } else {
                // 4. 若不能被100整除 → 直接是闰年
                isLeapYear = true;
            }
        } else {
            // 3. 不能被4整除 → 不是闰年
            isLeapYear = false;
        }

        // 6. 输出结果
        if (isLeapYear) {
            System.out.println(year + "年是闰年");
        } else {
            System.out.println(year + "年不是闰年");
        }

        scanner.close();
    }
}
