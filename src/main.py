import argparse
from services.file_loader import load_python_file
from core.analyzer import CodeAnalyzer
from core.feedback import FeedbackGenerator
from models.report import AnalysisReport
from core.renderer import ReportRenderer


def run_analysis(file_path: str):
    source_code = load_python_file(file_path)
    analyzer = CodeAnalyzer(source_code)

    total_functions = analyzer.count_functions()
    function_lengths = analyzer.function_lengths()

    feedback_engine = FeedbackGenerator()
    feedback_engine.analyze(total_functions, function_lengths)

    report = AnalysisReport(
        total_functions=total_functions,
        function_lengths=function_lengths,
        feedback=feedback_engine.get_feedback()
    )

    renderer = ReportRenderer()
    renderer.render_title()
    renderer.render_summary(report.summary())
    renderer.render_list(
        title="Pontos Positivos",
        items=report.strengths(),
        color="green"
    )
    renderer.render_list(
        title="Pontos de Atenção",
        items=report.improvements(),
        color="yellow"
    )
    renderer.render_list(
        title="Próximos Passos",
        items=report.next_steps(),
        color="cyan"
    )


def main():
    parser = argparse.ArgumentParser(
        description="MentorPy — Analisador pedagógico de código Python"
    )
    parser.add_argument(
        "file",
        help="Caminho para o arquivo Python a ser analisado"
    )

    args = parser.parse_args()
    run_analysis(args.file)


if __name__ == "__main__":
    main()
