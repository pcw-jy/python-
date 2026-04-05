lst1 = [1, 2, 3, 4, 5, 6, 6]
s1 = (12, 3, 4, 5, 6)
# 1.获取长度
print(len(lst1))
# 2.获取最大值
print(max(lst1))  # 6
# 3.获取最小值
print(min(lst1))  # 1
print(min((s1)))  # 3

for i, v in enumerate(lst1):
    print(f"下标{i}对应的元素是{v}")

# 4.将列表转换成集合 set()
s1 = set(lst1)
print(s1)
# list(容器)将给定容器转换为列表
# tuple(容器)将给定容器转换为元组
# str(容器)将给定容器转换为字符串
# set(容器)将给定容器转换为集合
