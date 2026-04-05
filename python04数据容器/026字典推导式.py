# 案例:创建一个字典:字典key是1-5数字,value是这个数字的2次方
# dict1 = {}
# for i in range(1, 6):
#     dict1[i] = i**2
# print(dict1)

# 使用字典推导式来实现
dict1 = {x: x ** 2 for x in range(1, 6)}
print(dict1)

# 案例:将两个列表合并为一个字典

list1 = ['name', 'age', 'gender']
list2 = ['Tom', 20, 'man']
# dict1 = {list1[i]: list2[i] for i in range(0len(list1))}
# print(dict1)
dict2 = {list1[x]: list2[x] for x in range(0, len(list1))}
print(dict2)

# 案例:提取字典中目标数据
counts = {'MBP': 268, 'HP': 125, 'DELL': 201, 'Lenovo': 199, 'acer': 99}
# 需求:提取上述电脑数量大于等于200的字典数据
dict3 = {key: value for key, value in counts.items() if value >= 200}
print(dict3)
