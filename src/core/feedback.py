from core.rules import PedagogicalRules


class FeedbackGenerator:
    def __init__(self):
        self.messages = []

    def analyze(self, functions: int, function_lengths: list[int]):
        rule = PedagogicalRules.few_functions(functions)
        if rule:
            self.messages.append(rule)

        for length in function_lengths:
            rule = PedagogicalRules.function_too_long(length)
            if rule:
                self.messages.append(rule)

    def get_feedback(self) -> list[str]:
        return self.messages
