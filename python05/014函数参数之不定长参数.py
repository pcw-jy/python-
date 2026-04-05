# 不定长参数也叫可变参数,用于不确定调用的时候会传递多少个参数(不传参也可以)的场景.

# 1.不定长参数的类型:1.立置传递 2.关键字传递

# 位置传递
def fun1(*args):
    print(args)


# 调用
# 注意:传进的所有参数都会被args变量收集,它会根据传进参数的位置合并为一个元组(tuple),args是元组类型,这就是位置传递
fun1("zs",12,"er")


# 不定长关键词参数
def fun2(**kwards):
    print(kwards)

fun2(name="zs",age=23,addr="hunanchangsha")