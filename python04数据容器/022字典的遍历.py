dict1 = {"name": "Tom", "age": 20, "gender": "男"}
# 1.遍历所有的键 keys() 获取所有的键 通过for循环实现遍历
print(dict1.keys(),type(dict1.keys()))# dict_keys
for key in dict1.keys():
    print(key)
# 2.遍历字典的value value() 获取到所有的值 通过for循环遍历
for value in dict1.values():
    print(value)
# 3.遍历字典的元素
for item in dict1.items():
    print(item)

# 4.遍历键值对
for key,value in dict1.items():
    print(f"{key} : {value}")

