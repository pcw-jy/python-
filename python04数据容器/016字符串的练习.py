# 给定一个字符串:"The best Python courses for selecting haokeyouxuan"
# 统计字符串内有多少个“u“字符
# 将字符串内的空格,全部替换为字符:“"
# 并按照”|“进行字符串分割,得到列表
str1 = "The best Python courses for selecting haokeyouxuan"
count = str1.count("u")
print(count)
new = str1.replace(" ","|")
print(new)
new2 = str1.split("|")
print(new2)