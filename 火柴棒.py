import mymodule                #导入模块
snum=6
print("你可以拼出这些数字：")
for i in range(112):
    if mymodule.match_num(i)==snum:   #调用模块内的match_num()函数
        print(i)
