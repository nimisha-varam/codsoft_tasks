
import tkinter as tk
from tkinter import messagebox
import ast
import operator

root = tk.Tk()
root.title("My Calculator")
root.geometry("400x560")
root.configure(bg="#EAF2F8")
root.resizable(False, False)

display = tk.Entry(
    root,
    font=("Arial", 22),
    justify="right",
    bd=4,
    relief="sunken"
)
display.pack(padx=20, pady=(25, 15), fill="x", ipady=12)


def button_click(value):
    display.insert(tk.END, value)


def clear_display():
    display.delete(0, tk.END)


def delete_last():
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current[:-1])


def calculate():
    expression = display.get()

    if not expression:
        return

    expression = expression.replace("×", "*").replace("÷", "/")

    allowed_operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.UAdd: operator.pos,
        ast.USub: operator.neg
    }

    def evaluate(node):
        if isinstance(node, ast.Expression):
            return evaluate(node.body)

        elif isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        elif isinstance(node, ast.BinOp) and type(node.op) in allowed_operators:
            left = evaluate(node.left)
            right = evaluate(node.right)

            if isinstance(node.op, ast.Div) and right == 0:
                raise ZeroDivisionError

            return allowed_operators[type(node.op)](left, right)

        elif isinstance(node, ast.UnaryOp) and type(node.op) in allowed_operators:
            return allowed_operators[type(node.op)](evaluate(node.operand))

        else:
            raise ValueError("Invalid expression")

    try:
        result = evaluate(ast.parse(expression, mode="eval"))
        display.delete(0, tk.END)
        display.insert(0, str(result))

    except ZeroDivisionError:
        messagebox.showerror("Math Error", "Cannot divide by zero")

    except (ValueError, SyntaxError, TypeError, OverflowError):
        messagebox.showerror("Error", "Invalid calculation")


button_frame = tk.Frame(root, bg="#EAF2F8")
button_frame.pack(padx=15, pady=10, fill="both", expand=True)

for i in range(4):
    button_frame.grid_columnconfigure(i, weight=1, uniform="buttons")

for i in range(5):
    button_frame.grid_rowconfigure(i, weight=1)

button_7 = tk.Button(button_frame, text="7", font=("Arial", 16), width=4, height=1, command=lambda: button_click("7"))
button_7.grid(row=0, column=0, padx=4, pady=4, sticky="nsew")

button_8 = tk.Button(button_frame, text="8", font=("Arial", 16), width=4, height=1, command=lambda: button_click("8"))
button_8.grid(row=0, column=1, padx=4, pady=4, sticky="nsew")

button_9 = tk.Button(button_frame, text="9", font=("Arial", 16), width=4, height=1, command=lambda: button_click("9"))
button_9.grid(row=0, column=2, padx=4, pady=4, sticky="nsew")

button_add = tk.Button(button_frame, text="+", font=("Arial", 16), width=4, height=1, command=lambda: button_click("+"))
button_add.grid(row=0, column=3, padx=4, pady=4, sticky="nsew")

button_4 = tk.Button(button_frame, text="4", font=("Arial", 16), width=4, height=1, command=lambda: button_click("4"))
button_4.grid(row=1, column=0, padx=4, pady=4, sticky="nsew")

button_5 = tk.Button(button_frame, text="5", font=("Arial", 16), width=4, height=1, command=lambda: button_click("5"))
button_5.grid(row=1, column=1, padx=4, pady=4, sticky="nsew")

button_6 = tk.Button(button_frame, text="6", font=("Arial", 16), width=4, height=1, command=lambda: button_click("6"))
button_6.grid(row=1, column=2, padx=4, pady=4, sticky="nsew")

button_subtract = tk.Button(button_frame, text="-", font=("Arial", 16), width=4, height=1, command=lambda: button_click("-"))
button_subtract.grid(row=1, column=3, padx=4, pady=4, sticky="nsew")

button_1 = tk.Button(button_frame, text="1", font=("Arial", 16), width=4, height=1, command=lambda: button_click("1"))
button_1.grid(row=2, column=0, padx=4, pady=4, sticky="nsew")

button_2 = tk.Button(button_frame, text="2", font=("Arial", 16), width=4, height=1, command=lambda: button_click("2"))
button_2.grid(row=2, column=1, padx=4, pady=4, sticky="nsew")

button_3 = tk.Button(button_frame, text="3", font=("Arial", 16), width=4, height=1, command=lambda: button_click("3"))
button_3.grid(row=2, column=2, padx=4, pady=4, sticky="nsew")

button_multiply = tk.Button(button_frame, text="×", font=("Arial", 16), width=4, height=1, command=lambda: button_click("×"))
button_multiply.grid(row=2, column=3, padx=4, pady=4, sticky="nsew")


button_0 = tk.Button(button_frame, text="0", font=("Arial", 16), width=4, height=1, command=lambda: button_click("0"))
button_0.grid(row=3, column=0, padx=4, pady=4, sticky="nsew")

button_decimal = tk.Button(button_frame, text=".", font=("Arial", 16), width=4, height=1, command=lambda: button_click("."))
button_decimal.grid(row=3, column=1, padx=4, pady=4, sticky="nsew")
button_double_zero = tk.Button(
    button_frame, text="00", font=("Arial", 16),
    width=4, height=1,
    command=lambda: button_click("00")
)
button_double_zero.grid(row=3, column=2, padx=4, pady=4, sticky="nsew")
button_divide = tk.Button(button_frame, text="÷", font=("Arial", 16), width=4, height=1, command=lambda: button_click("÷"))
button_divide.grid(row=3, column=3, padx=4, pady=4, sticky="nsew")
button_clear = tk.Button(
    button_frame, text="C", font=("Arial", 16),
    width=4, height=1, bg="#F5B7B1",
    command=clear_display
)
button_clear.grid(row=4, column=0, padx=4, pady=4, sticky="nsew")

button_delete = tk.Button(
    button_frame, text="⌫", font=("Arial", 16),
    width=4, height=1, bg="#FAD7A0",
    command=delete_last
)
button_delete.grid(row=4, column=1, padx=4, pady=4, sticky="nsew")

button_equal = tk.Button(
    button_frame, text="=", font=("Arial", 16),
    width=4, height=1, bg="#A9DFBF",
    command=calculate
)
button_equal.grid(row=4, column=2, columnspan=2, padx=4, pady=4, sticky="nsew")
root.mainloop()
