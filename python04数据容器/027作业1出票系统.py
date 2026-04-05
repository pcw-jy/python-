import random
m1 = random.randint(1, 13)
age = int(input("请输入您的年龄："))
if 4 <= m1 <= 10:
    if 18 <= age <= 60:
        print(f"现在是{m1}月，旺季，成人票，60元")
    elif age < 18:
        print(f"现在是{m1}月，旺季，儿童票，30元")
    else:
        print(f"现在是{m1}月，旺季，老年票，20元")
else:
    if age >= 18:
        print(f"现在是{m1}月，淡季，成人票，40元")
    else:
        print(f"现在是{m1}月，淡季，其他票，20元")
print("程序结束")
