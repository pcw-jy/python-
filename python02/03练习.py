num = 5
if int(input("请输入您猜的数字：")) == num:
    print("恭喜您一次猜中！")
elif int(input("请输入您第二次猜的数字：")) == num:
    print("恭喜您猜中了！")
elif int(input("请输入您第三次猜的数字：")) == num:
    print("恭喜您三次猜中了！")
else:
    print(f"很遗憾，您三次都没有猜中，正确答案是{num}")
