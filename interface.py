
import tkinter as tk
from tkinter import messagebox
from calculator import calculate
from history import CalculationHistory


class CalculatorApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Python Calculator")
        self.geometry("360x520")
        self.resizable(False, False)
        self.configure(bg="#202124")

        self.history = CalculationHistory()
        self.expression = tk.StringVar()

        self.create_interface()

    def create_interface(self):
        display = tk.Entry(
            self,
            textvariable=self.expression,
            font=("Arial", 25),
            justify="right",
            bg="#303134",
            fg="white",
            insertbackground="white",
            relief="flat"
        )
        display.pack(fill="x", padx=15, pady=20, ipady=15)

        buttons = [
            ["C", "(", ")", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["0", ".", "^", "√"],
            ["H", "%", "=", "⌫"]
        ]

        for row in buttons:
            frame = tk.Frame(self, bg="#202124")
            frame.pack(expand=True, fill="both", padx=10)

            for symbol in row:
                button = tk.Button(
                    frame,
                    text=symbol,
                    font=("Arial", 16),
                    bg="#3c4043" if symbol not in "=C" else "#5f6368",
                    fg="white",
                    relief="flat",
                    command=lambda s=symbol: self.on_button(s)
                )
                button.pack(side="left", expand=True, fill="both", padx=3, pady=3)

    def on_button(self, symbol):
        if symbol == "C":
            self.expression.set("")
        elif symbol == "⌫":
            self.expression.set(self.expression.get()[:-1])
        elif symbol == "=":
            self.solve()
        elif symbol == "H":
            self.show_history()
        elif symbol == "√":
            self.expression.set(self.expression.get() + "sqrt(")
        elif symbol == "%":
            self.expression.set(self.expression.get() + "/100")
        else:
            self.expression.set(self.expression.get() + symbol)

    def solve(self):
        try:
            expression = self.expression.get()
            result = calculate(expression)
            self.history.add(expression, result)
            self.expression.set(str(result))
        except ZeroDivisionError:
            messagebox.showerror("Ошибка", "Деление на ноль!")
        except Exception:
            messagebox.showerror("Ошибка", "Некорректное выражение!")

    def show_history(self):
        items = self.history.get_all()
        if not items:
            messagebox.showinfo("История", "История вычислений пуста.")
            return

        messagebox.showinfo("История вычислений", "\n".join(items))
