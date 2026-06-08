# -*- coding: utf-8 -*-
"""
猜数字游戏
程序随机生成 1 到 100 之间的整数，用户通过输入来猜测，直到猜对为止。
"""

"""
这样就是注释，类似/*  */
"""

"""
我是修改
"""

"""
我是修改2
"""

import random


def main():
    """游戏主函数：控制整个猜数字流程。"""

    # 随机生成 1 到 100 之间的目标数字（包含 1 和 100）
    target = random.randint(1, 100)

    # 记录用户已经猜了多少次
    guess_count = 0

    # 打印欢迎信息和游戏规则
    print("欢迎来到猜数字游戏！")
    print("我已经想好了一个 1 到 100 之间的整数，请开始猜吧。")
    print("-" * 40)

    # 循环接收用户输入，直到猜对为止
    while True:
        # 获取用户输入，并去除首尾空格
        user_input = input("请输入你猜的数字：").strip()

        # 校验输入是否为有效整数
        if not user_input.isdigit():
            print("请输入有效的整数！")
            continue

        # 将字符串转换为整数
        guess = int(user_input)

        # 校验数字是否在 1 到 100 的范围内
        if guess < 1 or guess > 100:
            print("请输入 1 到 100 之间的数字！")
            continue

        # 每猜一次，计数加 1
        guess_count += 1

        # 比较用户猜测与目标数字，给出提示
        if guess > target:
            print("猜大了")
        elif guess < target:
            print("猜小了")
        else:
            # 猜对了，显示结果并结束游戏
            print("-" * 40)
            print(f"恭喜你，猜对了！答案是 {target}。")
            print(f"你一共猜了 {guess_count} 次。")
            break
        # 打印一段文本鼓励还没猜对答案的用户
        print("没关系，再试一次吧！\n")


# 当直接运行此脚本时，执行 main 函数
if __name__ == "__main__":
    main()
