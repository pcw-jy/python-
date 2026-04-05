# 1.集合.add(元素) 集合内添加一个元素
set1 = {1, 2, 3, 4, 5, 6, 7}
set1.add(8)
set1.add(8)
print(set1)

# 2.集合.remove(元素) 移除集合内指定的元素
set2 = {1, 2, 3, 4, 5, 6, 7}
set2.remove(6)
print(set2)

# 3.集合.pop()       从集合中随机取出一个元素
set3 = {1, 2, 3, 4, 5, 6, 7}
set31 = set3.pop()
print(set31)

# 4.集合.clear()     将集合清空
set4 = {1, 2, 3, 4, 5, 6, 7}
set4.clear()
print(set4)

# 5.len(集合)         得到一个整数,记录了集合的元素数量
set5 = {1, 2, 3, 4, 5, 6, 7}
print(len(set5))