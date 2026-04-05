# 演示格式化输出的两种方式
# 方式一 格式化符号
stu_id = 1
stu_name = "周杰伦"
stu_age = 28
stu_height = 1.81
print("老师们好，我的学号是%d，我的名字是%s，年龄是%d，身高是%.2f"%(stu_id,stu_name,stu_age,stu_height))
# %.2表示保留两位小数

# 方式二 f-格式化符号
print(f"老师们好，我的学号是{stu_id}，我的名字是{stu_name}，年龄是{stu_age}，身高是{stu_height}")


# 转义字符 \n表示换行符号,\t表示制表符Tab(四个空格)
print(f"老师们好，我的学号是{stu_id}\n我的名字是{stu_name}\n年龄是{stu_age}\n身高是{stu_height}")
print(f"老师们好，我的学号是{stu_id}\t我的名字是{stu_name}\t年龄是{stu_age}\t身高是{stu_height}")



# 结束符号
# 在进行输出操作时，会自动换行   是因为print（）语法默认具有换行的功能
# 想要替换换行功能 需要用到end = \t
print("住在山里面，真不错。",end="\t")
print("住在山里面，真不错。",end="\t")
print("住在山里面，真不错。")