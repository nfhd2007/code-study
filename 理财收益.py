money=100000            #本金100000元
year=   0               #理财年数赋初值为0
while money >= 0:
    money = money * (1+0.037)-20000 #计算新的理财金额
    year = year + 1           #理财年数加1
print(year,"年后资金被全部取出")    #输出结果
