# 通过文件读取操作，读取此文件，统计yummy单词出现的次数
# 1.打开文件
count = 0
with open("word.txt", 'r', encoding='utf-8') as f:
    # 2.读取文件
    for line in f:
        line.count("yummy")
        count += 1

print(f"{count}次")
# 注意:文件不存在的情况下.读取就会出现异常FileNotFoundError
