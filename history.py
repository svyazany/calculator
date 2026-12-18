class CalculationHistory:
    def __init__(self):
        self.items = []

    def add(self, expression, result):
        self.items.append(f"{expression} = {result}")

    def get_all(self):
        return self.items