#必修一p41
money: int(input("请输入本金："))  #本金50000元
rate = [0.0325, 0.03, 0.03, 0.02, 0.0175]  #利率列表
for lilv in rate:
    money = money * (1 + lilv)  #计算每年存款总额
print("5年以后存款总额：", money, "元")  #输出结果
