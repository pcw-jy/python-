# 追加数据到demo1.txt
# 1.打开文件  a模式是追加
with open("demo1.txt", 'a', encoding='utf-8') as f:
    f.write("yaoyanni \n wcnm")
    f.flush()
