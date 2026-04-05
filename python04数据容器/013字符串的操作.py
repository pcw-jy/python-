# 1.查询方法
# find(): 查询字串第一次出现的位置 不存在-1（前加r代表从右侧开始查找）
# index():查询字串第一次出现的位置 不存在则报错
# count():统计子串出现的次数
# len():统计长度
str1 = "hello world,hello python python hello china"
# 查询hello子串出现的位置
print(f'hello出现的位置是{str1.find("hello")}')  # 不会报错，不存在报-1（前面加r是从右侧开始）
# print(f"hello出现的位置是{str1.index('his')}")  # 会报错
print(f'hello出现的次数是{str1.count("hello",10,29)}')
