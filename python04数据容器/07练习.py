# 案例: 取出列表内的偶数
# 定义一个列表，内容是：[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# 遍历列表，取出列表内的偶数，并存入一个新的列表对象中
# 使用while循环和for循环各操作一次
list = [0, 1, 2, 3, 4, 5, 6]
list2 = []
# i = 0
# while i < len(list):
#     if list[i] % 2 == 0:
#         list2.append(list[i])
#     i = i + 1
# print(list2)
for x in list:
    if list[x] % 2 ==0:
        list2.append(list[x])
print(list2)

