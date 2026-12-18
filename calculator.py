import ast
import math
import operator


OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
}

FUNCTIONS = {
    "sqrt": math.sqrt,
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,
    "log": math.log10,
    "ln": math.log,
}

CONSTANTS = {
    "pi": math.pi,
    "e": math.e,
}


def _evaluate(node):
    if isinstance(node, ast.Constant):
        if isinstance(node.value, bool) or not isinstance(node.value, (int, float)):
            raise ValueError("Недопустимое значение")
        return node.value

    if isinstance(node, ast.BinOp):
        operator_type = type(node.op)

        if operator_type not in OPERATORS:
            raise ValueError("Недопустимая операция")

        left = _evaluate(node.left)
        right = _evaluate(node.right)

        if operator_type is ast.Pow and abs(right) > 100:
            raise ValueError("Слишком большая степень")

        return OPERATORS[operator_type](left, right)

    if isinstance(node, ast.UnaryOp):
        value = _evaluate(node.operand)

        if isinstance(node.op, ast.UAdd):
            return value

        if isinstance(node.op, ast.USub):
            return -value

        raise ValueError("Недопустимый знак")

    if isinstance(node, ast.Name):
        if node.id in CONSTANTS:
            return CONSTANTS[node.id]

        raise ValueError("Неизвестная константа")

    if isinstance(node, ast.Call):
        if not isinstance(node.func, ast.Name):
            raise ValueError("Недопустимая функция")

        function_name = node.func.id

        if function_name not in FUNCTIONS:
            raise ValueError("Неизвестная функция")

        if len(node.args) != 1 or node.keywords:
            raise ValueError("Функция принимает один аргумент")

        argument = _evaluate(node.args[0])

        return FUNCTIONS[function_name](argument)

    raise ValueError("Недопустимое выражение")


def calculate(expression):
    expression = expression.strip().replace("^", "**")

    if not expression:
        raise ValueError("Пустое выражение")

    tree = ast.parse(expression, mode="eval")

    result = _evaluate(tree.body)

    if isinstance(result, complex):
        raise ValueError("Комплексные числа не поддерживаются")

    if not math.isfinite(result):
        raise ValueError("Результат не является конечным числом")

    return result