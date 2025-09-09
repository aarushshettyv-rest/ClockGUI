import os, sys, tkinter as tk, tkinter.font as tkFont
from time import strftime

if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS  # when running from frozen exe
else:
    base_path = os.path.dirname(__file__)

FONT_FILE = os.path.join(base_path, "DS-DIGIT.TTF")

root = tk.Tk()
root.title("Digital Clock")

try:
    digital_font_big = tkFont.Font(file=FONT_FILE, size=120)
    digital_font_small = tkFont.Font(file=FONT_FILE, size=50)
except Exception:
    digital_font_big = ("Helvetica", 120, "bold")
    digital_font_small = ("Helvetica", 50, "bold")

clock_label = tk.Label(root, font=digital_font_big, bg="black", fg="lime")
clock_label.pack(anchor='center', fill='both', expand=1)

date_label = tk.Label(root, font=digital_font_small, bg="black", fg="lime")
date_label.pack(anchor='s', fill='both', expand=1)

def update_clock():
    current_time = strftime("%H:%M:%S")
    current_date = strftime("%A, %d %B %Y")
    clock_label.config(text=current_time)
    date_label.config(text=current_date)
    root.after(1000, update_clock)

root.resizable(False, False)
update_clock()
root.mainloop()
