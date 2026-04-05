balance = 10000
for i in range(1,21):
    import random
    x = random.randint(1,11)
    print(balance)
    if balance == 0:
        break
    if x >= 5:
        print("绩效分不低于5，可以领取工资")
        balance = balance - 1000
    if x < 5:
        print("绩效分低于5，不可以领取工资")
        continue
