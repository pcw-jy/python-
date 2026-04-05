from typing import Tuple, List

t1 = ('周杰伦', 11, ['football', 'mucic'])
t2 = ()
# t2 = t1.index(11)
# print(t2)
print(t1[0])
# 可以修改列表中的元素
del t1[2][0]
print(t1)
t1[2].append("coding")
print(t1)
