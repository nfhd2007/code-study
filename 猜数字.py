#必修一p53

import random
num=random.randint(1,100)
cs=int(0)

shu=int(input("请输入猜测的数字（1至100的整数）："))

while shu!=num:
    cs = cs + 1
    shu = int(input("不正确，请再次输入："))

print("你猜对了！")
print("猜测的次数："+str(cs))
