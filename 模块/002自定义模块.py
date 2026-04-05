# 使用自定义模块中的test函数
# 导入自定义模块
# from my_module import test
# from my_module2 import test
# 当导入多个模块的时候,且模块内有同名功能.当调用这个同名功能的时候,调用到的是后面导入的模块的功能。
# test(10,29)
# test(10,20)

from my_module import test
test(10, 20)
