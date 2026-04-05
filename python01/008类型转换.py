# 注意；int(x) 只能转换本身就为数字的字符串 非数字的字符串不能转换
text = "90" # 字符串类型 --> 整数
text0 = "我不是一个数字"
# int(x) 将字符转换程整数
print(type(text)) #<class 'str'>
num = int(text)  #<class 'int'>
print(num,type(num))
# print(num+100)

text1 = "1.82"
height = float(text1)
print(height,type(height))

num1 = 100
str_num = str(num1)
print(type(str_num)) # <class 'str'>