# 在前面的函数学习中,我们一直使用的函数,都是接受数据作为参数
# 数字，字符串，字典、列表、元组等
# 其实,我们学习的函数本身,也可以作为参数传入另一个函数内。
def test_fun(a):
    print(a)


test_fun([1, 2, 3, 4])
test_fun(12)
test_fun("zs")


# 我们学习的函数本身,也可以作为参数传入另一个函数内


def test_fun1(computer):
    rs = computer(1, 2)
    print(rs)


def computer(a, b):
    return a+b


def computer1(a,b):
    return a*b



test_fun1(computer1)  # 注意不需要加括号.因为加了括号就变成调用函数,就不是作为参数传递的
