champion=['A','B','C','D']  #设置选手列表
for i in champion:           #枚举选手编号
    cond=(i!='A')+(i=='C')+(i=='D')+(i!='D')  #对话转译
    if cond==3:
        print("冠军是:",i)