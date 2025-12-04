import tkinter as tk
from tkinter import messagebox


class CalculatorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculator")
        self.geometry("400x500")
        self.resizable(False, False)

        self.expression = ""
        self.equation = tk.StringVar()
        self.memory = 0

        self._create_widgets()
        self._bind_keys()

    def _create_widgets(self):
        # Memory display label
        memory_label = tk.Label(self, text="Memory: 0", font=("Segoe UI", 12), bg="#f0f0f0", fg="#555555")
        memory_label.grid(row=0, column=0, columnspan=4, sticky="w", padx=10, pady=(5, 0))
        self.memory_label = memory_label

        entry = tk.Entry(self, textvariable=self.equation, font=("Segoe UI", 18), bd=4, relief="ridge",
                         justify="right", bg="#ffffff", fg="#000000")
        entry.grid(row=1, column=0, columnspan=4, pady=(3, 10), sticky="we", padx=5)

        # Configure grid columns to remove gaps
        for col in range(4):
            self.columnconfigure(col, weight=1, pad=0)

        btn_specs = [
            ("MC", 2, 0, self.memory_clear, "#e8eaed"), ("MR", 2, 1, self.memory_recall, "#e8eaed"), ("M+", 2, 2, self.memory_add, "#e8eaed"), ("M-", 2, 3, self.memory_subtract, "#e8eaed"),
            ("C", 3, 0, self.clear, "#f28b82"), ("⌫", 3, 1, self.backspace, "#fbbc04"), ("%", 3, 2, lambda: self.press('%'), "#fbbc04"), ("/", 3, 3, lambda: self.press('/'), "#fbbc04"),
            ("7", 4, 0, lambda: self.press('7'), "#ffffff"), ("8", 4, 1, lambda: self.press('8'), "#ffffff"), ("9", 4, 2, lambda: self.press('9'), "#ffffff"), ("*", 4, 3, lambda: self.press('*'), "#fbbc04"),
            ("4", 5, 0, lambda: self.press('4'), "#ffffff"), ("5", 5, 1, lambda: self.press('5'), "#ffffff"), ("6", 5, 2, lambda: self.press('6'), "#ffffff"), ("-", 5, 3, lambda: self.press('-'), "#fbbc04"),
            ("1", 6, 0, lambda: self.press('1'), "#ffffff"), ("2", 6, 1, lambda: self.press('2'), "#ffffff"), ("3", 6, 2, lambda: self.press('3'), "#ffffff"), ("+", 6, 3, lambda: self.press('+'), "#fbbc04"),
            ("00", 7, 0, lambda: self.press('00'), "#ffffff"), ("0", 7, 1, lambda: self.press('0'), "#ffffff"), (".", 7, 2, lambda: self.press('.'), "#ffffff"), ("=", 7, 3, self.equalpress, "#8ab4f8"),
        ]

        for (text, r, c, cmd, bg) in btn_specs:
            btn = tk.Button(self, text=text, command=cmd, bg=bg, fg="#000000",
                            font=("Segoe UI", 16), bd=0, relief="flat", width=3, height=1, activebackground="#dddddd")
            btn.grid(row=r, column=c, padx=0, pady=0, sticky="nsew")

    def _bind_keys(self):
        for key in '0123456789.+-*/()%':
            self.bind(key, lambda e, k=key: self.press(k))
        self.bind('<Return>', lambda e: self.equalpress())
        self.bind('<BackSpace>', lambda e: self.backspace())
        self.bind('<Escape>', lambda e: self.clear())

    def press(self, val):
        # Map percent to /100 for convenience
        if val == '%':
            self.expression += '%'
        else:
            self.expression += str(val)
        self.equation.set(self.expression)

    def clear(self):
        self.expression = ''
        self.equation.set('')

    def backspace(self):
        self.expression = self.expression[:-1]
        self.equation.set(self.expression)

    def equalpress(self):
        try:
            expr = self.expression.replace('×', '*').replace('÷', '/')
            # Basic support: allow percent by converting 'number%' to (number/100)
            # We'll replace occurrences like '50%' with '(50/100)'
            import re
            expr = re.sub(r"(\d+(?:\.\d+)?)%", r"(\1/100)", expr)

            # Evaluate in a restricted environment
            result = eval(expr, {"__builtins__": None}, {})
            self.equation.set(str(result))
            self.expression = str(result)
        except Exception:
            self.equation.set('Error')
            self.expression = ''

    def memory_clear(self):
        self.memory = 0
        self.memory_label.config(text="Memory: 0")

    def memory_recall(self):
        self.equation.set(str(self.memory))
        self.expression = str(self.memory)

    def memory_add(self):
        try:
            expr = self.expression.replace('×', '*').replace('÷', '/')
            import re
            expr = re.sub(r"(\d+(?:\.\d+)?)%", r"(\1/100)", expr)
            result = eval(expr, {"__builtins__": None}, {})
            self.memory += result
            self.memory_label.config(text=f"Memory: {self.memory}")
            self.expression = ''
            self.equation.set('')
        except Exception:
            self.equation.set('Error')
            self.expression = ''

    def memory_subtract(self):
        try:
            expr = self.expression.replace('×', '*').replace('÷', '/')
            import re
            expr = re.sub(r"(\d+(?:\.\d+)?)%", r"(\1/100)", expr)
            result = eval(expr, {"__builtins__": None}, {})
            self.memory -= result
            self.memory_label.config(text=f"Memory: {self.memory}")
            self.expression = ''
            self.equation.set('')
        except Exception:
            self.equation.set('Error')
            self.expression = ''


def main():
    app = CalculatorApp()
    app.mainloop()


if __name__ == '__main__':
    main()
