# 一个python文件 就是一个模块
# 定义一个test函数
__all__ = ["test", "test1"]  # 如果一个模块文件中有_al1_变量 当使用from xxx import*导入时,只能导入这个列表中的元素


def test(a, b):
    print(a + b)


def test1(a):
    print(a)


# 测试函数是否能正常使用
# test(10,20) # 此时,无论是当前文件,还是其他已经导入了该模块的文件,在运行的时候都会自动执行test 函数的调用
# 解决方法
# 只有在当前文件中调用函数 其他文件不符合条件 则不调用该函数
if __name__ == '__main__':
    test(10, 134)
