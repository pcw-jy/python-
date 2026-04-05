# 2.字符串的修改操作
# 字符串序列.replace(旧子串,新子串,替换次数)
# 注意:字符串是不可变类型 进行修改的时候 返回一个修改后的字符串

# 3.分割 split():按照指定字符分割字符串 字符串序列.split(分割字符,num)

# 4.字符串或子串.join(多个字符串组成的序列):用一个字符或子串合并字符串，即是将多个字符串合并为一个新的字符串。
str1 = "hello world,hello python python,hello china"
# 将 hello 修改为 你好
str2 = str1.replace("hello","你好")
print(str2)
str3 = str1.split(",",2)
print(str3)
# 用@符号重新拼接子串列表
str4 = "@".join(str3)
print(str4)