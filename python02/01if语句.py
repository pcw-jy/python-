#判断输入的年龄是否成年
age=int(input("请输入你的年龄"))
#判断
if age >= 18:
    #条件满足执行的语句
    print("恭喜你，年龄是%d，已成年" % age)
else:
    print("很遗憾，您的年龄是%d，未成年" % age)
print("程序结束")