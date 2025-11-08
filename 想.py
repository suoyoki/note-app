import tkinter as tk
import threading
import time
import random

tips =[''

]
def show_warm_tip():
    root = tk.Tk()
    #root.overrideredirect(True)# 去掉窗口边框
    root.attributes('-topmost', True)  # 窗口置顶

    tip = random.choice(tips)
    label = tk.Label(
        root,
        text=tip,
        font=('微软雅黑', 16),
        bg=random.choice(['lightpink', 'skyblue', 'lightgreen', 'lavender','lightyellow','plum','coral','bisque','aquamarine','mistyrose','honeydew','lavenderblush','oldlace']),  # 随机背景色
        fg=random.choice(['black'])  # 随机文字色
    )
    label.pack(padx=20, pady=10)

    x = random.randint(0, 1900)
    y = random.randint(0, 1000)
    root.geometry(f"200x80+{x}+{y}")

    root.after(7000, root.destroy)
    root.mainloop()

threads = []
for _ in range(800):
    t = threading.Thread(target=show_warm_tip)
    threads.append(t)
    time.sleep(0.05)  # 间隔启动线程
    t.start()