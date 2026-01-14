from rich.console import Console
from rich.panel import Panel
from rich.table import Table


class ReportRenderer:
    def __init__(self):
        self.console = Console()

    def render_title(self):
        self.console.print(
            Panel.fit(
                "[bold green]MentorPy — Relatório Pedagógico[/bold green]",
                border_style="green"
            )
        )

    def render_summary(self, summary: dict):
        table = Table(title="Resumo Técnico", show_header=False)
        table.add_column("Campo", style="bold")
        table.add_column("Valor")

        for key, value in summary.items():
            table.add_row(key.replace("_", " ").title(), str(value))

        self.console.print(table)

    def render_list(self, title: str, items: list[str], color: str):
        if not items:
            self.console.print(
                Panel(
                    "Nenhum item identificado.",
                    title=title,
                    border_style=color
                )
            )
            return

        content = "\n".join(f"- {item}" for item in items)

        self.console.print(
            Panel(
                content,
                title=title,
                border_style=color
            )
        )
