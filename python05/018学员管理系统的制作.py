# 1. 显示功能界面
# 2.用户输入功能序号
# 3.根据用户输入的功能序号,执行不同的功能(函数)
# 定义函数
# 调用函数

# 定义一个变量
stu_dict = {"id": "001", "name": "王鹏程", "tel": "1835"}
stu_info = [stu_dict]

# 1.显示功能界面
# 定义一个函数
def print_info():
    print("_" * 20)
    print("欢迎登录学员系统")
    print("1.添加学员")
    print("2.删除学员")
    print("3.修改学员信息")
    print("4.查询学员信息")
    print("5.显示所有学员信息")
    print("6.退出系统")
    print("-" * 20)
    return


# 添加学员需求分析
# 1. 接收用户输入学员信息,并保存
# 2. 判断是否添加学员信息
# 2.1如果学员姓名已经在在,则报错提示
# 2.2 如果学员姓名不存在,则准备空字典,将用户输入的数据追加到字典,再列表追加字典数
# 据
# 3. 对应的if条件成立的位置调用该函数
def add_stu():
    """添加学员"""
    new_id = input("请输入学号")
    new_name = input("请输入姓名")
    new_tel = input("请输入手机号")
    # 检测用户是否存在
    global stu_info
    for i in stu_info:
        if new_name == i["name"]:
            print("用户已存在")
            return
        # 循环结束后，没有return的话说明用户的输入不存在，接下来添加学员
    stu_dict = {}
    stu_dict["name"] = new_name
    stu_dict["id"] = new_id
    stu_dict["tel"] = new_tel
    stu_info.append(stu_dict)

    print(stu_info)


# 删除学员需求分析
# 按用户输入的学员学号进行删除
# 1.用户输入目标学员学号
# 2.检查这个学员是否存在
# 2.1如果存在,则列表删除这个数据
# 2.2如果不存在,则报错,并重新辅入
# 3.对应的if条件成立的位置调用该函数
def del_stu():
    while True:
        """删除学员"""
        # 1.接收用户学号
        del_id = int(input("请输入学号"))
        global stu_info
        for i in stu_info:
            if 0 <= del_id <= len(stu_info):
                f = int(input("请确认（1.是  2.否）"))
                if f == 1:
                    del stu_info[del_id]
                    print("已删除该学员信息")
                    print(stu_info)  # 检查是否修改成功
                    break
                else:
                    print("已取消删除操作")
            else:
                print("学员不存在,请重输")


# 修 改 学 员 需 求 分 析
# 1. 用户输入目标学员学号
# 2. 检查这个学员是否存在
# 2.1 如果存在,显示此学员信息,并供用户输入新的信息
# 2.2 如果不存在,则报错,并重新输入
# 3. 对应的if条件成立的位置调用该函数
def update_stu():
    while True:
        num = int(input("请输入要修改的学员学号"))
        global stu_info
        if 0 <= num < len(stu_info):
            print(f"该学员学号是{stu_info[num]['id']},姓名是{stu_info[num]['name']},手机号码是{stu_info[num]['tel']}")
            # 输入修改后的信息
            new_id = input("请修改学号")
            new_name = input("请修改姓名")
            new_tel = input("请修改手机号")
            # 修改列表中对应的值
            stu_info[num]["id"] = new_id
            stu_info[num]["name"] = new_name
            stu_info[num]["tel"] = new_tel
            print(stu_info)
            break
        else:
            print("输入有误，请重新输入")


def show_all_stu():
    for i in stu_info:
        print(f'学号是{i["id"]},姓名是{i["name"]}，手机号码是{i["tel"]}')


# 查询学员需求分析
# 1. 用户输入目标学员姓名
# 2. 检查学员是否存在
# 2.1 如果存在,则显示这个学员的信息[
# 2.2 如果不存在,则报错提示
# 3. 对应的if条件成立的位置调用该函数
def sear_stu():
    while True:
        sear_name = input("请输入查询的人姓名：")
        global stu_info
        for i in stu_info:
            if sear_name != i["name"]:
                print("用户不存在")
            elif sear_name == i["name"]:
                print(f"学号是{i['id']}，姓名是{i['name']},手机号是{i['tel']}")
        p = int(input("是的继续查询1.是 2.否"))
        if p == 1:
            continue
        elif p == 2:
            break



while True:

    print_info()

    # 2.用户输入功能序号 并进行判断
    num = int(input("请输入序号"))
    if num == 1:
        print("添加学员")
        add_stu()
    elif num == 2:
        print("删除学员")
        del_stu()
    elif num == 3:
        print("修改学员信息")
        update_stu()
    elif num == 4:
        print("查询学员信息")
        sear_stu()
    elif num == 5:
        print("显示所有学员信息")
        show_all_stu()
    elif num == 6:
        print("退出系统")
        break
    else:
        print("序号错误")
