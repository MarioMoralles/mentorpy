class PedagogicalRules:

    @staticmethod
    def function_too_long(function_length: int) -> str | None:
        if function_length > 20:
            return (
                "A função possui muitos comandos. "
                "Considere dividir em funções menores para melhorar a leitura."
            )
        return None

    @staticmethod
    def few_functions(total_functions: int) -> str | None:
        if total_functions == 1:
            return (
                "O código possui apenas uma função. "
                "Tente dividir responsabilidades em funções menores."
            )
        return None
