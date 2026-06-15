package chapter03.section02;

import java.util.Scanner;

public class ScoreCalculator {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        // 输入成绩和奖惩信息
        System.out.print("请输入语文成绩: ");
        int chinese = scanner.nextInt();
        System.out.print("请输入数学成绩: ");
        int math = scanner.nextInt();
        System.out.print("请输入违纪积分: ");
        int disciplineScore = scanner.nextInt();
        // 计算量化成绩
        int score = calculateQuantifiedScore(chinese, math, disciplineScore);
        // 输出结果
        System.out.println("该同学的量化成绩为: " + score);
        scanner.close();
    }

    public static int calculateQuantifiedScore(int chinese, int math, int disciplineScore) {
        // 判断是否两门课都及格(60分及以上为及格)
        boolean chinesePass = chinese >= 60;
        boolean mathPass = math >= 60;
        int totalScore;
        if (chinesePass && mathPass) {
            // 两门都及格，成绩为两门之和
            totalScore = chinese + math;
        } else {
            // 至少一门不及格，总分扣10分
            totalScore = (chinese + math) - 10;
        }
        // 如果违纪积分小于0，量化成绩直接为0
        if (disciplineScore < 0) {
            totalScore = 0;
        }
        // 确保成绩不低于0
        return totalScore;
    }
}
