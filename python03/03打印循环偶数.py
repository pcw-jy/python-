# 打印0-100以内所有的偶数，统计偶数有多少个
# 1.打印1-100所有的数
# 循环初始值
i = 1
count = 0
while i <= 100:
    if i % 2 == 0:
        print(i)
        count = count + 1
    i = i + 1
print(f"程序结束,偶数的个数为{count}")