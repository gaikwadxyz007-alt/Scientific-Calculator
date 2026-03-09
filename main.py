import tkinter as tk
from math import sin, cos, tan, sqrt, log10, log, radians, pi, e

class ScientificCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Scientific Calculator")
        self.root.geometry("420x620")
        self.root.configure(bg="#1e1e1e")
        self.root.resizable(False, False)

        self.expression = ""

        self.input_text = tk.StringVar()

        self.input_frame = tk.Frame(self.root, bg="#1e1e1e")
        self.input_frame.pack(fill="both")

        self.input_field = tk.Entry(
            self.input_frame,
            textvariable=self.input_text,
            font=("Arial", 24),
            bd=0,
            bg="#2d2d2d",
            fg="white",
            justify="right",
            insertbackground="white"
        )
        self.input_field.pack(fill="both", ipadx=8, ipady=20, padx=10, pady=15)

        self.buttons_frame = tk.Frame(self.root, bg="#1e1e1e")
        self.buttons_frame.pack()

        self.create_buttons()
        self.bind_keys()

    def bind_keys(self):
        self.root.bind("<Return>", lambda event: self.evaluate())
        self.root.bind("<BackSpace>", lambda event: self.backspace())
        self.root.bind("<Escape>", lambda event: self.clear())
        for key in "0123456789+-*/().":
            self.root.bind(key, self.key_input)

    def key_input(self, event):
        self.expression += event.char
        self.input_text.set(self.expression)

    def add_to_expression(self, value):
        self.expression += str(value)
        self.input_text.set(self.expression)

    def clear(self):
        self.expression = ""
        self.input_text.set("")

    def backspace(self):
        self.expression = self.expression[:-1]
        self.input_text.set(self.expression)

    def evaluate(self):
        try:
            expr = self.expression.replace("^", "**")
            result = eval(expr, {"__builtins__": None}, {
                "sin": lambda x: sin(radians(x)),
                "cos": lambda x: cos(radians(x)),
                "tan": lambda x: tan(radians(x)),
                "sqrt": sqrt,
                "log": log10,
                "ln": log,
                "pi": pi,
                "e": e
            })
            self.expression = str(result)
            self.input_text.set(self.expression)
        except Exception:
            self.input_text.set("Error")
            self.expression = ""

    def create_buttons(self):
        buttons = [
            ["C", "⌫", "(", ")", "/"],
            ["7", "8", "9", "*", "sqrt("],
            ["4", "5", "6", "-", "^"],
            ["1", "2", "3", "+", "%"],
            ["0", ".", "pi", "e", "="],
            ["sin(", "cos(", "tan(", "log(", "ln("]
        ]

        for r, row in enumerate(buttons):
            for c, btn in enumerate(row):
                if btn == "=":
                    command = self.evaluate
                    bg = "#ff9500"
                elif btn == "C":
                    command = self.clear
                    bg = "#d9534f"
                elif btn == "⌫":
                    command = self.backspace
                    bg = "#5bc0de"
                elif btn == "%":
                    command = lambda v="/100": self.add_to_expression(v)
                    bg = "#444"
                else:
                    command = lambda v=btn: self.add_to_expression(v)
                    bg = "#333"

                tk.Button(
                    self.buttons_frame,
                    text=btn,
                    command=command,
                    width=7,
                    height=2,
                    font=("Arial", 16, "bold"),
                    bg=bg,
                    fg="white",
                    bd=0,
                    activebackground="#555",
                    activeforeground="white"
                ).grid(row=r, column=c, padx=6, pady=6)

if __name__ == "__main__":
    root = tk.Tk()
    app = ScientificCalculator(root)
    root.mainloop()
