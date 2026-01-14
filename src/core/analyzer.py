import ast


class CodeAnalyzer:
    def __init__(self, source_code: str):
        self.tree = ast.parse(source_code)

    def count_functions(self) -> int:
        return sum(
            isinstance(node, ast.FunctionDef)
            for node in ast.walk(self.tree)
        )

    def function_lengths(self) -> list[int]:
        lengths = []

        for node in ast.walk(self.tree):
            if isinstance(node, ast.FunctionDef):
                lengths.append(len(node.body))

        return lengths
