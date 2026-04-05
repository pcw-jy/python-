# 打开文件
# open(name,mode,encoding)打开文件
# Scratches and Consoles
# name: 是要打开的目标文件名的字符串(可以包含文件所在的具体路径)。
# mode:设置打开文件的模式(访问模式):只读、写入、追加等。
#   r 读取
#   w 写入
#   a 追加
# encoding:编码格式(推荐使用UTF-8)
# 读写文件
#  1.read()       读取所有内容
#  read(num)      读取指定字节长度的内容
#  2.readlines    可以按照行的方式把整个文件中的内容进行一次性读取,并且返回的是一个列表,其中每一行的数据为一个元素。


# 关闭文件


# 打开文件  绝对路径
# f = open("D:\\Report.txt", mode='r', encoding='gbk')
# f = open("demo1.txt", mode='r', encoding='utf-8')  # 相对路径
f = open("a\\demo2.txt", mode='r', encoding='utf-8') # 用/代替\\是可以的
# 2.读取文件内容
# con = f.read(3)
# con = f.readline()
# con = f.readline()
# print(con)# 第一行
con = f.readline()
# print(con)# 第二行
while con:
    print(con)
    con = f.readline()


# 3.关闭文件
f.close()
