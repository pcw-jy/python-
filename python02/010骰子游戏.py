import random
num1 = random.randint(1,6)
num2 = random.randint(1,6)
num3 = random.randint(1,6)
max_num = 0
min_num = 0
if num3 > num2 and num3 > num1:
    max_num = num3
elif num2 > num1 and num2 > num3:
    max_num = num2
else:
    max_num = num1

if num3 < num2 and num3 < num1:
    min_num = num3
elif num2 < num1 and num2 < num3:
    min_num = num2
else:
    min_num = num1


if (max_num - min_num == 2) and (num3 != num2) and (num3 != num1) and (num1 != num2):
    print(f"骰子所投的数字分别是{num1}{num2}{num3},是顺子")
elif num2 == num3 == num1:
    print(f"骰子所投的数字分别是{num1}{num2}{num3},是豹子")
elif (num2 == num3 or num2 == num1 or num3 == num1):
    print(f"骰子所投的数字分别是{num1}{num2}{num3},是双")
else:
    print(f"骰子所投的数字分别是{num1}{num2}{num3},是单")
print("程序结束")