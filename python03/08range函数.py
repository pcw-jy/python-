"""
- range(num)
1.获取一个从0开始，到num结束的数字序列（不含num本身）
2.如range(5)取得的数据是：[0, 1, 2, 3, 4]

- range(num1,num2)
1.获得一个从num1开始，到num2结束的数字序列（不含num2本身）
2.如，range(5, 10)取得的数据是：[5, 6, 7, 8, 9]

- range(num1, num2, step)
1.获得一个从num1开始，到num2结束的数字序列（不含num2本身）
2.数字之间的步长，以step为准（step默认为1）
3.如，range(5, 10, 2)取得的数据是：[5, 7, 9]
"""
# range() 作用：生成指定的数字序列
# 需求：for循环实现打印1-10数字
for x in range(10):
    print(x+1)
print("=" * 20)
for x in range(10,21):
    print(x)
print("=" * 20)
for x in range(2,10,2):
    print(x)