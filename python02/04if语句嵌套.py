"""
演示嵌套的使用

"""
print("欢迎来到优课好选儿童游乐园，儿童免费，成人收费")
height = int(input("请输入你的身高："))
vip_lever = int(input("请告诉我你的vip等级："))
if height > 120:
    print("你的身高大于120cm，不可以免费")
    print("不过如果你的vip等级高于3，可以免费游玩")
    if vip_lever > 3:
        print("恭喜你，你的vip等级大于3，可以免费游玩。")
    else:
        print("sorry,需要补票10元")
else:
    print("欢迎你小朋友，可以免费游玩")
