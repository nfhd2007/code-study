#必修一p16
print("这是一个有关百鸡百钱问题的程序")

#输入数据
ji = 100
qian = 100

gong: int = 1
while gong < 14:
    a = 100 - 7 * gong
    mu = a / 4
    xiao = 6 * gong + 3 * mu
    b = mu % 1

    if b == 0:
        print("公鸡有：", gong, "只")
        print("母鸡有：", mu, "只")
        print("小鸡有：", xiao, "只")
        print("\n")
        gong = gong + 1
    else:
        gong = gong + 1
