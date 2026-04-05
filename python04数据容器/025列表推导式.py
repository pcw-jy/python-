# 推导式概念: 一种python书写风格 帮助我们更加简约优雅的代码实现创建序列
# 一.列表推导式

# 1.创建一个1-10元素列表
# list1 = []
# for i in range(1,11):
#     list1.append(i)
# print(list1 )
# 以上不够优雅
list1 = [i for i in range(1, 11)]
print(list1)

# 2.创建一个1-10之间偶数的列表
# for x in range(1,11):
#     if x % 2 == 0:
#         list1.append(x)
# print(list1)
list2 = [x for x in range(1, 11) if x % 2 == 0]
print(list2)