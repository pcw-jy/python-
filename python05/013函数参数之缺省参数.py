# 缺省参数:也叫默认参数,用于定义函数,为参数提供默认值,调用函数时可不传该默认参数的
# 值(注意:所有位置参数必须出现在默认参数前,包括函数定义和调用)
def user_info(name, age, addr="地球村"):
    print(f"姓名是{name},年龄是{age},地址是{adds}")


# 默认参数可以省略
user_info(name="wpc",age=19)
# 若有自己的定义
user_info(name="lisi",age=20,addr="湖南长沙")
user_info(name="lisi",addr="湖南长沙",age=20)
# 如果使用默认参数 必须要在位置参数之前
user_info("小明",20,addr="湖南湘潭")