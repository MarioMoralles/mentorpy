from pathlib import Path


def load_python_file(file_path: str) -> str:
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {file_path}")

    if path.suffix != ".py":
        raise ValueError("O arquivo precisa ser .py")

    return path.read_text(encoding="utf-8")
