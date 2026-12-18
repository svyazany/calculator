from pathlib import Path


class CalculationHistory:
    def init(self, filename="history.txt"):
        self.filename = Path(filename)
        self.items = []
        self.load()

    def load(self):
        if self.filename.exists():
            with self.filename.open("r", encoding="utf-8") as file:
                self.items = [
                    line.strip()
                    for line in file
                    if line.strip()
                ]

    def add(self, expression, result):
        record = f"{expression} = {result}"

        self.items.append(record)

        with self.filename.open("a", encoding="utf-8") as file:
            file.write(record + "\n")

    def get_all(self):
        return self.items.copy()

    def clear(self):
        self.items.clear()
        self.filename.write_text("", encoding="utf-8")