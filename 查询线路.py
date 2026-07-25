import tkinter as tk

# 创建主窗口
root = tk.Tk()
root.title("旅行线路查询")
root.geometry("1000x600")

# 文本框容器
text_frame = tk.Frame(root)
text_frame.pack(fill="both", expand=True, padx=12, pady=(10, 5))

# 多行文本框
text = tk.Text(text_frame, font=("微软雅黑", 11))
# 滚动条
scroll_bar = tk.Scrollbar(text_frame, command=text.yview)

text.pack(side="left", fill="both", expand=True)
scroll_bar.pack(side="right", fill="y")
text.config(yscrollcommand=scroll_bar.set)

# 查询功能函数
def query_route():
    text.delete(1.0, tk.END)
    try:
        with open("旅行线路.txt", "r", encoding="gbk") as f:
            content = f.read()
        text.insert(tk.END, content)
    except FileNotFoundError:
        text.insert(tk.END, "错误：旅行线路.txt 文件不存在")
    except Exception as e:
        text.insert(tk.END, f"读取失败：{e}")

# 查询按钮
query_btn = tk.Button(root, text="点击查询所有线路", command=query_route, height=2, width=20)
query_btn.pack(pady=(5, 12))

# 窗口循环
root.mainloop()