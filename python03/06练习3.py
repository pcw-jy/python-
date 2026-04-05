import random
i = 1
while i <= 3:
    num = random.randint(1, 100)
    c = 1
    print(f"第{i}回合开始！")
    while c <= 5:
        j = int(input(f"请输入你第{c}次所猜的数字："))
        if j == num:
            print("猜对了")
            break
        elif j < num:
            print("猜小了")
        else:
            print("猜大了")
        c += 1
    if c > 5:
        print(f"本轮已经结束，本轮失败，正确答案是{num}")
    print(f"第{i}回合结束！")
    i += 1
print("游戏结束")