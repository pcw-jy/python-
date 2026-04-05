# 演示逻辑运算符的使用
# 对布尔类型的值进行运算
# and运算特点；两边运算结果都为Ture 结果才为Ture
a = 10
b = 20
c = 30
rs = (a > b) and (a > c) # False and False = False
print(rs)
print((a < c ) and (a < b)) # Ture and Ture = Ture
print((a < c ) and (a > b)) # Ture and False = False
print((a > c ) and (a < b)) # Fslse and Ture = False

# 或运算特点
# 两边运算的结果 只要有一个Ture结果就为Ture
print((a < c ) or (a < b)) # Ture or Ture = Ture
print((a > c ) or (a < b)) # Fslse or Ture = Ture
print((a > c ) or (a > b)) # False or False = False
print((a < c ) or (a < b)) # Ture or False = Ture


# not 非运算 取反运算
print(not (a > b)) # not False = Ture
print(not (a < b)) # not TUre = False