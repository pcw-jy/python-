name_list = ["周杰伦", "林俊杰", "王力宏", "王一博", "易烊千玺", "周杰伦"]
# 1.append() 追加元素到列表中
# print(name_list)
# 往列表中添加迪丽热巴
# name_list.append("迪丽热巴")
# print(name_list) # 列表可以修改

# 2.extend(数据容器) 将数据容器的元素追加到列表中
# name_list2 = ["杨紫","周笔畅","刘亦菲"]
# name_list.extend(name_list2)
# print(name_list)

# 3.insert(下标,元素) 在指定的位置添加元素
# name_list.insert(3,"王源")
# print(name_list)

# 4.del 列表(下标) 删除列表指定下标元素
# del name_list[3]
# print(name_list)

# 5.列表.pop(下标) 删除列表指定下标元素，返回删除的这个元素
# rs = name_list.pop(5)
# print(f"删除的元素是{rs}")

# 6.列表.remove(元素) 从前向后，删除此元素第一个匹配项
name_list.remove("周杰伦")
print(name_list)

# 7.列表.dear() 清空列表
# name_list.clear()
# print(name_list)

# 8.列表.count(元素) 统计此元素在列表中出现的次数
# print(f"周杰伦出现的次数为{name_list.count('周杰伦')}")

# 9.index() 获取元素所在下标 如没有该元素 就会报错
# print(f"易烊千玺所在的下标为{name_list.index('易烊千玺')}")

# 10.len(列表名称) 获取列表的个数
# print(f"一共有{len(name_list)}个帅哥")
