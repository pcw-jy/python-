# 1.新增元素 语法:字典序列[key] = 值
stu_dict = {"zc": 20, "lisi": 21, "小张": 25, "小李": 22}
# 1.添加一个新元素
stu_dict["小明"] = 20

# 2.删除元素 del() / del: 删除字典或删除字典中指定键值对。
# 2.删除zc这一元素
# 方式一：del stu_dict["zc"]
# print(stu_dict)
# 方式二：del(stu_dict["zc"])
# print(stu_dict)

# 3.清空元素 dict.clear():清空字典
# stu_dict.clear()
# print(stu_dict)

# 4.修改元素 字典序列[key]=值
# 将小李的年龄改为26
# stu_dict["小李"] = 26

# 5.查询元素
# 5.1 通过key值查找
# 打印小张的年龄
print(stu_dict["小张"])
# 5.2 通过get()查找 字典序列.get(key,默认值)
# # 注意:如果当前查找的key不存在则返回第二个参数(默认值),如果省略第二个参数,则返回None
sge = stu_dict.get("小陈", 0) # 注意:如果当前查找的key不存在则返回第二个参数(默认值),如果省略第二个参

# 5.3 keys() 获取所有的key
# 查询所有学生姓名
dict_name = stu_dict.keys ()
print(dict_name)
print(type(dict_name)) # dict_keys

# 5.4 values()获取所以的value
# 查询所有的学生年龄
dict_age = stu_dict.values()
print(dict_age)

# 5.5 items()获取所有的键值对组合
dict_items = stu_dict.items()
print(dict_items)
