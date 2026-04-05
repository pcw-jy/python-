print("欢迎来到汝州动物园！！！")
height = int(input("请输入您的身高【cm】："))
age = int(input("请输入您的年龄："))
VIP_level = int(input("请输入您的VIP等级【1-4】："))
if height <= 150:
    print(f"您的身高是{height}，可以免票游玩")
elif age <= 18:
    print(f"您的年龄是{age}，可以免票游玩")
elif VIP_level >= 3:
    print(f"您的VIP等级是{VIP_level}，可以免票游玩")
else:
    print("请购票游玩！")