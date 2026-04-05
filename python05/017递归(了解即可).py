# 什么是递归：递归是一种编程思想,应用场景:
# 在我们日常开发中,如果要遍历一个文件夹下面所有的文件,通常会使用递归来实现;
# 特点:
# 1.函数内部自己调用自己
# 2.必须有出口


# 实例:3以内数字累加和
#
3 + 2 + 1


def sum_numbers(num):
    # 1.如果是1,直接返回1 -- 出口
    if num == 1:
        return 1
    # 2.如果不是1,重复执行累加:
    result = num + sum_numbers(num - 1)
    # 3.返回累加结果
    return result


sum_result = sum_numbers(3)
# 输出结果为6
print(sum_result)
