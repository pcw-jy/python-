import random
computer = random.randint(0,2)
print("0--石头 1--剪刀 2--布")
user = int(input("请输入猜拳的数字："))
if (computer == 0 and user == 1) or (computer == 1 and user == 2) or (computer == 2 and user == 0):
    print(f"您输了，很遗憾!电脑猜拳的数字为{computer}")
elif user > 2:
    print("输入错误，请输入0-2之间的数")
elif (computer == 1 and user == 0) or (computer == 2 and user == 1) or (computer == 0 and user == 2):
    print(f"恭喜您，您赢了！电脑猜拳的数字为{computer}")
elif computer == user:
    print("平局")
