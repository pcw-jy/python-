# 普通函数和匿名函数区别
# def关键字,可以定义带有名称的函数
# lambda关键字,可以定义匿名函数(无名称)
# 有名称的函数,可以基于名称重复使用。
# 无名称的匿名函数,只可临时使用一次。


# 定义一个普通函数


def test_fun(func):
    rs = func(12, 3, 5)
    print(rs)


"""
def func(a,b,c):
    return a+b+c


fun(func)

"""
# 使用匿名函数


# lambda 传入参数:函数体(只能有一行代码)

# 将函数作为参数传递
# test_fun(my_fun)


# 可以使用Lamdba定义匿名函数 然后将匿名函数作为参数传递
# lambda 是关键字,表示定义匿名函数
# 传入参数表示匿名函数的形式参数,如:x,y表示接收2个形式参数
# 函数体,就是函数的执行逻辑,要注意:只能写一行,无法写多行代码


test_fun(lambda a, b, c: a + b + c)
# 可以省略return
test_fun(lambda a, b, c:a* b* c)
