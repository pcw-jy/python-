# 关键字参数:函数调用时通过“键=值”形式传递参数.


def user_info(name, age, gender):
    print(f"您的名字是:{name},年龄是:{age},性别是:{gender}")


# 关键字传参
user_info(name="小明", age=20, gender="男")
# 可以不按照固定顺序
user_info(age=20, gender="男", name="小明")
# 可以和位置参数混用,位置参数必须在前,且匹配参数顺序
user_info("小明", age=20, gender="男")