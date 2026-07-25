from tkinter import *

root = Tk()                      #创建一个窗口
root.title("加密")           #设置窗口标题
root.geometry('1000x600')         #设置窗口大小
root.resizable(0,0)              #禁止调整窗口大小
varin=StringVar()                  #定义StringVar()类型

Label(root, text='请输入明文', font=('Arial', 10)).pack()
mingwen =(Text(root, width=40, height=8))
mingwen.pack()
Label(root, text='以下为密文', font=('Arial', 10)).pack()
miwen =(Text(root, width=40, height=8))
miwen.pack()

def CaesarCipher():                #Button按钮激发函数
    c=mingwen.get("0.0","end")[:-1] #获取Text组件mingwen的明文内容
    b=""
    miwen.delete("0.0","end")        #清空Text组件miwen的内容
    for i in range(len(c)):           #获取明文内容的每一个字符，并加密
        #判断a～w或A～W间的字母
        if 'a'<=c[i]<='w' or 'A'<=c[i]<='W':
            b=b+chr(ord(c[i])+3)      #生成密文
        #判断x～z或X～Z间的字母
        elif 'x'<=c[i]<='z' or 'X'<=c[i]<='Z':
            b=b+chr(ord(c[i])-26+3)   #生成密文
        else:
            b=b+c[i]                   #字母以外的明文内容不变
    miwen.insert("0.0",b)             #在Text组件miwen中显示结果

#在窗口上建一个Button按钮
Button(root, text="加密", command=CaesarCipher, relief="solid",width=10).pack()

root.mainloop()                  #进入事件（消息）循环