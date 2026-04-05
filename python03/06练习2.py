i = 1
total = 0
while i <= 100:
    if i % 3 == 0 and i % 5 == 0:
        total += i
    i += 1
    print(i)
print(total)