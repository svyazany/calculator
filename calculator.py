import math


def calculate(expression):
    allowed = {
        "sqrt": math.sqrt,
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "pi": math.pi,
        "e": math.e
    }

    expression = expression.replace("^", "**")
    result = eval(expression, {"__builtins__": {}}, allowed)

    if not isinstance(result, (int, float)):
        raise ValueError("Некорректный результат")

    return result