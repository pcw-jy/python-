for i in range(1,101):
    print(f"今天是喜欢小美的第{i}天")
    print("给小美送早餐")
    print("给小美送午餐")
    if int(input("小美今天开不开心【0-不开心  1-开心】")) == 0:
        print("小美今天不开心")
        print("下次再送")
        continue
    print("继续送晚餐")
