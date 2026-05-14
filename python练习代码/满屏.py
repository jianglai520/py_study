import tkinter as tk
import random
import threading
import time

def dow():
    window = tk.Tk()
    width = window.winfo_screenwidth()
    height = window.winfo_screenheight()
    a = random.randrange(0, width)
    b = random.randrange(0, height)
    window.title("666")
    window.geometry("220x50" + "+" + str(a) + "+" + str(b))
    tk.Label(window,
    text = "好好生活",
    bg = '#843cff',
    font = ("楷体",18),
    foreground = "white",
    width = 25, height = 4
    ).pack()
    window.mainloop()

threads = []
for i in range(300):
    t = threading.Thread(target = dow)
    threads.append(t)
    time.sleep(0.001)
    threads[i].start()
