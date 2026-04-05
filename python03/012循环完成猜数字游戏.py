import random
x = random.randint(1,100)
count = 0
while True:
    i = int(input("请输入数字："))
    if i > x:
        print("猜大了，请重试！")
    elif i < x:
        print("猜小了，请重试！")
    else:
        print("猜对了！")
        break
    count += 1
print(f"您猜了{count + 1}次")


