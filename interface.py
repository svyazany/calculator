
import tkinter as tk
from tkinter import messagebox

from calculator import calculate
from history import CalculationHistory


class CalculatorApp(tk.Tk):

    def __init__(self):
        super().__init__()

        self.title("Calculator")
        self.geometry("380x560")
        self.resizable(False, False)
        self.configure(bg="#202124")

        self.history = CalculationHistory()
        self.expression = tk.StringVar()

        self.create_interface()

        self.bind_all("<Return>", self._on_enter)
        self.bind_all("<KP_Enter>", self._on_enter)
        self.bind_all("<Escape>", self._on_escape)

    def create_interface(self):
        title = tk.Label(
            self,
            text="CALCULATOR",
            font=("Arial", 16, "bold"),
            bg="#202124",
            fg="white"
        )
        title.pack(pady=(15, 5))

        self.display = tk.Entry(
            self,
            textvariable=self.expression,
            font=("Arial", 25),
            justify="right",
            bg="#303134",
            fg="white",
            insertbackground="white",
            relief="flat"
        )
        self.display.pack(
            fill="x",
            padx=15,
            pady=15,
            ipady=15
        )

        buttons = [
            ["C", "(", ")", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["0", ".", "^", "√"],
            ["H", "%", "=", "⌫"],
            ["sin", "cos", "tan", "log"],
            ["ln", "pi", "e", "mod"]
        ]

        for row in buttons:
            frame = tk.Frame(self, bg="#202124")
            frame.pack(
                expand=True,
                fill="both",
                padx=10
            )

            for symbol in row:
                button = tk.Button(
                    frame,
                    text=symbol,
                    font=("Arial", 13),
                    bg="#5f6368" if symbol in ("=", "C") else "#3c4043",
                    fg="white",
                    activebackground="#70757a",
                    activeforeground="white",
                    relief="flat",
                    command=lambda s=symbol: self.on_button(s)
                )

                button.pack(
                    side="left",
                    expand=True,
                    fill="both",
                    padx=3,
                    pady=3
                )

    def _on_enter(self, event=None):
        self.solve()
        return "break"

    def _on_escape(self, event=None):
        self.expression.set("")
        return "break"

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

        elif symbol == "mod":
            self.expression.set(self.expression.get() + "%")

        elif symbol in ("sin", "cos", "tan", "log", "ln"):
            self.expression.set(
                self.expression.get() + symbol + "("
            )

        elif symbol == "pi":
            self.expression.set(self.expression.get() + "pi")

        else:
            self.expression.set(
                self.expression.get() + symbol
            )

        self.display.focus_set()

    def solve(self):
        expression = self.expression.get().strip()

        if not expression:
            return

        try:
            result = calculate(expression)

            if isinstance(result, float) and result.is_integer():
                result = int(result)

            self.history.add(expression, result)
            self.expression.set(str(result))

        except ZeroDivisionError:
            messagebox.showerror(
                "Ошибка",
                "Деление на ноль!"
            )

        except Exception as error:
            messagebox.showerror(
                "Ошибка",
                str(error) or "Некорректное выражение!"
            )

    def show_history(self):
        items = self.history.get_all()

        if not items:
            messagebox.showinfo(
                "История",
                "История вычислений пуста."
            )
            return

        history_window = tk.Toplevel(self)
        history_window.title("История вычислений")
        history_window.geometry("350x400")
        history_window.configure(bg="#202124")

        text = tk.Text(
            history_window,
            font=("Arial", 12),
            bg="#303134",
            fg="white",
            relief="flat"
        )
        text.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        text.insert("1.0", "\n".join(items))
        text.config(state="disabled")

        clear_button = tk.Button(
            history_window,
            text="Очистить историю",
            font=("Arial", 11),
            bg="#5f6368",
            fg="white",
            command=lambda: self.clear_history(history_window)
        )
        clear_button.pack(pady=10)

    def clear_history(self, window):
        if messagebox.askyesno(
            "Подтверждение",
            "Удалить всю историю вычислений?"
        ):
            self.history.clear()
            window.destroy()
