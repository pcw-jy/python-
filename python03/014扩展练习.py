# 5)统计3个班成绩情况，每个班有5名同学，
# 求出各个班的平均分和所有班级的平均分[学生的成绩从键盘输入]。

"""
12345
12345
12345

需要使用到循环嵌套 来实现成绩的录入
外循环控制班级的个数 3
内循环控制每个班的人数 5

"""
all_score = 0
for x in range(1,4):
    total_score = 0
    for y in range(1,6):
        score = int(input(f"输入第{x}班第{y}个同学的成绩："))
        total_score = score + total_score
    print(f"第{x}班的平均分为{total_score / 5}")
    all_score =total_score + all_score
print(f"所有学生的平均分为{all_score / 15}")
