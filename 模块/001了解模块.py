"""
什么是模块?
Python模块(Module),是一个Python文件,以.py结尾. 模块能定义函数,类和变量,模块里也能包
含可执行的代码

——————————————————————————————————————————————————————————————————————————————
模块的作用:
python中有很多各种不同的模块,每一个模块都可以帮助我们快速的实现一些功能,比如实现和时间相
关的功能就可以使用time模块,我们可以认为一个模块就是一个工具包,每一个工具包中都有各种不同的
工具供我们使用进而实现各种不同的功能.

大白话:模块就是一个Python文件,里面有类、函数、变量等,我们可以拿过来用(导入模块去使用)
——————————————————————————————————————————————————————————————————————————————
模块的导入方式:
1.import 模块名
2.from模块名import类、变量、方法等
3.from 模块名 import*
4.import 模块名 as 别名
5.from 模块名 import 功能名 as别名
"""
# 1.import 模块名

import random
import time

num = random.randint(1, 10)
time.sleep(10)
print(num)

# 2.from模块名import类、变量、方法等
from random import randint
num2 = randint(1, 10)
print(num2)

# 3.from 模块名 import*
from time import *
sleep(3)  # 不需要 模块名称.方法名() 调用
print("hello")

# 4.import 模块名 as 别名
import  time as t
t.sleep(2)
print("hello")

# 5.from 模块名 import 功能名 as别名
from time import sleep as sl
sl(2)
print("hello")


