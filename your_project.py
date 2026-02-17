import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("350x250")

        tk.Label(root, text="Number 1:").grid(row=0, column=0, pady=5)
        self.num1 = tk.Entry(root)
        self.num1.grid(row=0, column=1)

        tk.Label(root, text="Number 2:").grid(row=1, column=0, pady=5)
        self.num2 = tk.Entry(root)
        self.num2.grid(row=1, column=1)

        tk.Button(root, text="+", width=5, command=self.add).grid(row=2, column=0)
        tk.Button(root, text="-", width=5, command=self.subtract).grid(row=2, column=1)
        tk.Button(root, text="*", width=5, command=self.multiply).grid(row=3, column=0)
        tk.Button(root, text="/", width=5, command=self.divide).grid(row=3, column=1)

        self.result_label = tk.Label(root, text="Result: ", font=("Arial", 12))
        self.result_label.grid(row=4, column=0, columnspan=2, pady=10)

    def get_values(self):
        try:
            return float(self.num1.get()), float(self.num2.get())
        except ValueError:
            self.result_label.config(text="Result: Invalid input")
            return None, None

    def add(self):
        n1, n2 = self.get_values()
        if n1 is not None:
            self.result_label.config(text=f"Result: {n1 + n2}")

    def subtract(self):
        n1, n2 = self.get_values()
        if n1 is not None:
            self.result_label.config(text=f"Result: {n1 - n2}")

    def multiply(self):
        n1, n2 = self.get_values()
        if n1 is not None:
            self.result_label.config(text=f"Result: {n1 * n2}")

    def divide(self):
        n1, n2 = self.get_values()
        if n1 is not None:
            if n2 == 0:
                self.result_label.config(text="Result: Cannot divide by zero")
            else:
                self.result_label.config(text=f"Result: {n1 / n2}")

if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()
