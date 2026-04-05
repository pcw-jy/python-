import random
num = random.randint(1,10)
user1 = int(input("请输入要猜的数字【0-10】"))
if user1 != num:
    if user1 > num:
        print("大了")
    if user1 < num:
        print("小了")
    print("第一次机会用完了，未猜中")
    user2 = int(input("请输入要猜的数字【0-10】"))
    if user2 != num:
        if user2 > num:
            print("大了")
        if user2 < num:
            print("小了")
        print("第二次未猜中，继续第三次")
        user3 = int(input("请输入要猜的数字【0-10】"))
        if user3 != num:
            print(f"第三次猜错了，很遗憾，没有机会了，猜的数字是{num}")
        else:
            print("第三次猜中了")
    else:
            print("恭喜您，第二次猜中了")
else:
    print("恭喜您！猜中了")
