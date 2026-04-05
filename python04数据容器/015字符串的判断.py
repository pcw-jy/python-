# 演示字符串的判断
# startswith():检查字符串是否是以指定子串开头,是则返回True,否则返回False。如果设置开始和结束位置下标,则在指定范围内检查。
# 字符串序列.startswith(子串,开始位置下标,结束位置下标)

str1 = "hello world, hello python python, hello china"
# 1.判断是否以hello子串作为开始，得到一个结论 Ture或者False
rs = str1.startswith("hello")
print(f"是否以hello作为开始{rs}")

# endswith():检查字符串是否是以指定子串结尾,是则返回True,否则返回False。如果设置开始和结束位置下标,则在指定范围内检查。
# 字符串序列.endswith(子串,开始位置下标,结束位置下标)
# 2.判断是否以china作为结束
rs1 = str1.endswith("china")
print(rs1)
