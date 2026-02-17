import tkinter as tk
from tkinter import simpledialog, messagebox

root = tk.Tk()
root.withdraw()

name = simpledialog.askstring("Hi, tkinter","คุณชื่ออะไร?")

if name:
    messagebox.showinfo("สวัสดีครับ", f"คุณ, {name}!")
else:
    messagebox.showwarning("เดี๋ยวก่อน!", f"คุณยังไม่ได้กรอกชื่อ!")

root.destroy()