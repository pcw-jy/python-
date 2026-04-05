# 案例一：求1-100的和
# 1.定义变量保存的结果
# 2.定义循环初始值
sum = 0
i = 1
while i <= 100:
    sum = sum + i
    i = i + 1
    print(sum,i)
print(f"1+2+3+...+100={sum}")