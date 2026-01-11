import math
import tkinter as tk
from tkinter import messagebox

class AdvancedCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Calculator")
        self.root.geometry("400x600")

        self.display = tk.Entry(root, font=("Arial", 20), borderwidth=2, relief="solid", justify="right")
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")

        self.current_input = ""
        self.operation = ""
        self.first_number = 0
        self.second_number = 0
        self.result = 0

        # Buttons
        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3),
            ('C', 5, 0), ('sin', 5, 1), ('cos', 5, 2), ('tan', 5, 3),
            ('log', 6, 0), ('sqrt', 6, 1), ('^', 6, 2), ('(', 6, 3),
            (')', 7, 0), ('pi', 7, 1), ('e', 7, 2), ('!', 7, 3)
        ]

        for (text, row, col) in buttons:
            button = tk.Button(root, text=text, font=("Arial", 14), command=lambda t=text: self.on_button_click(t))
            button.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")

        # Configure grid weights
        for i in range(8):
            root.grid_rowconfigure(i, weight=1)
        for j in range(4):
            root.grid_columnconfigure(j, weight=1)

    def on_button_click(self, char):
        if char == 'C':
            self.clear()
        elif char == '=':
            self.calculate()
        elif char in ['+', '-', '*', '/', '^']:
            if self.current_input:
                self.first_number = float(self.current_input)
                self.operation = char
                self.current_input = ""
                self.display.delete(0, tk.END)
        elif char in ['sin', 'cos', 'tan', 'log', 'sqrt', '!', 'pi', 'e']:
            self.apply_function(char)
        else:
            self.current_input += char
            self.display.delete(0, tk.END)
            self.display.insert(0, self.current_input)

    def clear(self):
        self.current_input = ""
        self.operation = ""
        self.first_number = 0
        self.second_number = 0
        self.result = 0
        self.display.delete(0, tk.END)

    def calculate(self):
        try:
            if self.operation and self.current_input:
                self.second_number = float(self.current_input)
                if self.operation == '+':
                    self.result = self.first_number + self.second_number
                elif self.operation == '-':
                    self.result = self.first_number - self.second_number
                elif self.operation == '*':
                    self.result = self.first_number * self.second_number
                elif self.operation == '/':
                    if self.second_number == 0:
                        raise ValueError("Division by zero")
                    self.result = self.first_number / self.second_number
                elif self.operation == '^':
                    self.result = self.first_number ** self.second_number
                self.display.delete(0, tk.END)
                self.display.insert(0, str(self.result))
                self.current_input = str(self.result)
                self.operation = ""
        except Exception as e:
            messagebox.showerror("Error", str(e))
            self.clear()

    def apply_function(self, func):
        try:
            if func in ['pi', 'e']:
                if func == 'pi':
                    result = math.pi
                elif func == 'e':
                    result = math.e
            elif self.current_input:
                num = float(self.current_input)
                if func == 'sin':
                    result = math.sin(math.radians(num))
                elif func == 'cos':
                    result = math.cos(math.radians(num))
                elif func == 'tan':
                    result = math.tan(math.radians(num))
                elif func == 'log':
                    if num <= 0:
                        raise ValueError("Logarithm of non-positive number")
                    result = math.log10(num)
                elif func == 'sqrt':
                    if num < 0:
                        raise ValueError("Square root of negative number")
                    result = math.sqrt(num)
                elif func == '^':
                    self.operation = '^'
                    self.first_number = num
                    self.current_input = ""
                    return
                elif func == '!':
                    if num < 0 or not num.is_integer():
                        raise ValueError("Factorial of negative or non-integer")
                    result = math.factorial(int(num))
            else:
                raise ValueError("No input for function")
            self.display.delete(0, tk.END)
            self.display.insert(0, str(result))
            self.current_input = str(result)
        except Exception as e:
            messagebox.showerror("Error", str(e))
            self.clear()

if __name__ == "__main__":
    root = tk.Tk()
    calc = AdvancedCalculator(root)
    root.mainloop()

