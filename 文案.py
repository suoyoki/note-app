import tkinter as tk
import random
import threading
import time

def show_warm_tip():
    windos=tk.Tk
    screen_width=window.winfo_screenwidth()
    screen_height= window.winfo_screenheight()

    window_width=250
    window_height=60
    x=random.randrange(0,screen_width-window_width)
    y=random.randrange(0,screen_height-window_height)

    window.title('温馨提示')
    window.geometry(f"{window_width}x{window_height}+{x}+{y}")
    tips=[
        '陈楚滢天天开心''陈楚滢天天开心''好好吃饭'
        '每天都要元气满满！''梦想成真''保持好心情'
        '别熬夜''我想你了''早点休息''天冷了，多穿衣服'
        '别熬夜''顺顺利利''多喝水呀''好好爱自己''保持好心情'
    '今天过的开心嘛''梦想成真''金榜题名''记得吃水果']
    tip=random.choice(tips)
    bg_colors=[
        'lightpink','skyblue','lightgreen','lavender','lightyellow','coral','bisque','aquamarine','mistyrose','honeydew','lavenderblush','oldlace'
    ]
    bg=random.choice(bg_colors)
    tk.label(
        window,
        text=tip,
        bg=bg,
        font=('微软雅黑',16),
        width=30,
        height=3
    ).pack()
    window.attributes('-topmost',True)
    window.mainloop()
    threads=[]
    for i in range(40):
        t=threading.Thread(target=show_warm_tip)
        threads.append(t)
        time.sleep(0.005)
        threads[i].start()













root.overrideredirect(True)




































