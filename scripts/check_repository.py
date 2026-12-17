"""Checagem estrutural dos notebooks. Não executa treinamento nem valida métricas."""
from pathlib import Path
import ast
import json

ROOT = Path(__file__).resolve().parent.parent


def main():
    errors = []
    cells = 0
    notebooks = sorted((ROOT / "notebooks").rglob("*.ipynb"))
    for path in notebooks:
        nb = json.loads(path.read_text(encoding="utf-8"))
        if nb.get("nbformat") != 4:
            errors.append(f"{path.name}: formato de notebook inesperado")
        for i, cell in enumerate(nb["cells"], 1):
            if cell["cell_type"] != "code":
                continue
            cells += 1
            if cell.get("outputs") or cell.get("execution_count") is not None:
                errors.append(f"{path.name}:{i}: saídas de execução não limpas")
            try:
                ast.parse("".join(cell["source"]))
            except SyntaxError as err:
                errors.append(f"{path.name}:{i}: {err}")
    for new_file in (ROOT / "scripts").glob("*.py"):
        ast.parse(new_file.read_text(encoding="utf-8"))
    if errors:
        raise SystemExit("\n".join(errors))
    if not notebooks:
        raise SystemExit("Nenhum notebook encontrado.")
    print(f"OK: {len(notebooks)} notebooks, {cells} células de código; sintaxe e saídas verificadas.")


if __name__ == "__main__":
    main()
