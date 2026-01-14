class AnalysisReport:
    def __init__(
        self,
        total_functions: int,
        function_lengths: list[int],
        feedback: list[str]
    ):
        self.total_functions = total_functions
        self.function_lengths = function_lengths
        self.feedback = feedback

    def summary(self) -> dict:
        return {
            "total_functions": self.total_functions,
            "average_function_size": (
                sum(self.function_lengths) / len(self.function_lengths)
                if self.function_lengths else 0
            )
        }

    def strengths(self) -> list[str]:
        strengths = []

        if self.total_functions >= 2:
            strengths.append(
                "O código está dividido em mais de uma função, o que melhora a organização."
            )

        return strengths

    def improvements(self) -> list[str]:
        return self.feedback

    def next_steps(self) -> list[str]:
        return [
            "Pratique dividir funções longas em funções menores.",
            "Dê nomes mais descritivos às funções.",
            "Evite funções que fazem mais de uma coisa."
        ]
