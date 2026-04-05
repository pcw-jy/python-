age = int(input("请输入您的年龄："))
time = int(input("请输入您的入职时间【年】："))
level = int(input("请输入您的级别【1-4】："))
if 18 <= age < 30:
    print("您的年龄在18-30之间，可以参与领奖")
    if time > 2 or level > 3:
        print("条件符合，奖品已发放！")
    else:
        print("条件不符合，领取失败！")
else:
    print("年龄不符合，不能参与领奖")