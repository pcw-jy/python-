# 思考:如果函数没有使用return语句返回数据,那么函数有返回值吗?
def say_hello():
    print("hello")
    return None  # 函数默认都有一个return None


rs = say_hello()
print(rs)  # None 没有定义return的时候 也是有返回值 这个返回值就是None类型
# None表示没有返回值.空值 没有意义
