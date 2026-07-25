from tkinter import *
import datetime

root = Tk()                      #创建一个窗口
root.title("解密")           #设置窗口标题
root.geometry('1000x600')         #设置窗口大小
root.resizable(0,0)              #禁止调整窗口大小
varin=StringVar()                  #定义StringVar()类型
varout=StringVar()

def jiemi():
    d1=datetime.datetime.now()        #获取当前系统时间d1
    p=int(varin.get())                #获取输入文本框的数字密码
    for i in range(0,p+1):            #从0循环到正确密码数值
        if i==p:                      #如果密码相同
            d2=datetime.datetime.now()#获取当前系统时间d2
            d=d2-d1                   #取得时间差
            #在输出文本框中显示解密用时
            varout.set(str(d.seconds)+"秒"+str(d.microseconds/1000)+"毫秒")


Entry(root,textvariable=varin,width=550).pack()

#在窗口上建一个文本框
Entry(root,textvariable=varout,width=550).pack()

#在窗口上建一个Button按钮
Button(root, text="解密", command=jiemi, relief="solid",width=10).pack()

root.mainloop()                  #进入事件（消息）循环