from tkinter import *                  #导入tkinter模块

root = Tk()                            #创建一个窗口
root.title("旅行线路")                 #设置窗口标题
root.geometry('1000x600')              #设置窗口大小
root.resizable(0,0)                    #禁止调整窗口大小

#在窗口上建一个“添加线路”按钮
Button(root, text="添加线路", relief="solid",width=10,height=2).pack()

#下面的代码实现在窗口上添加一个“查询线路”按钮的功能
Button(root,text="查询线路",relief="solid",width=10,height=2).pack()
root.mainloop()