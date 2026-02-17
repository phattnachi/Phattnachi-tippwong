import tkinter as tk

root = tk.Tk()
root.title("Hello, tkinter!")
root.geometry("400x300")

label = tk.Label(root, text="Hello, Tkinter!", font=("Arial", 16))
label.pack(pady=50)

root.mainloop()
