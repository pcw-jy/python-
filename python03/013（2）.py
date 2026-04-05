import random
balance = 10000
loop = True
while loop:
    for x in range(1,21):
        performance = random.randint(1,11)
        if performance >= 5:
            print(f"编号为{x}的员工绩效是{performance}，可领取工资1000元",end = "")
            balance -= 1000
            print(f",账户剩余{balance}")
        if balance == 0:
            loop = False
            break


