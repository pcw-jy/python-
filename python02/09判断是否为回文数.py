num = int(input("请输入一个五位数：")) #12345
gewei = num % 10
shiwei = num // 10 % 10
qianwei = num // 1000 % 10
wanwei = num // 10000
if gewei == wanwei and shiwei == qianwei:
    print("该五位数是回文数")
else:
    print("该五位数不是回文数")
