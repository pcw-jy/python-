def fun1():
    # return 1
    # return 2
    return 1, 2
# 需要有两个返回值
# 1.如果需要两个返回值 通过return 值1, 值2
# 2.return后面不能跟其他内容 是不可达代码 因为程序执行到return就结束了
rs = fun1()
print(rs)# tuple 元组类型
# 拆包处理 定义俩变量分别接收返回的两个结果
num1, num2 = fun1()
print(num1, num2)