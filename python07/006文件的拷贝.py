# 我们现在要做的就是:
# 读取文件
# 将文件写出到bill.txt.bak文件作为备份
# 同时,将文件内标记为测试的数据行丢弃


# 1.打开文件 以r模式打开 读取数据
f1 = open("bill.txt", 'r', encoding="utf-8")
# 第二个文件写入
f2 = open("bill.txt.bak", 'w', encoding="utf-8")
# 3.读取数据 写入到备份
for line in f1:
    line = line.strip()
    # 判断是否是测试数据
    if line.split(",")[-1] == '测试':
        continue
    f2.write(line)
    # 手动写入换行
    f2.write("\n")
    f2.flush()

f1.close()
f2.close()