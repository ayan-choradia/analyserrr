from pathlib import Path

import nbformat
from nbclient import NotebookClient
from nbconvert import HTMLExporter


ROOT = Path(__file__).resolve().parents[3]
NOTEBOOK = ROOT / "sp500_bonds_analysis.ipynb"
OUTPUTS = ROOT / "outputs"


def execute_notebook(notebook_path: Path = NOTEBOOK) -> Path:
    OUTPUTS.mkdir(exist_ok=True)
    with notebook_path.open("r", encoding="utf-8") as f:
        nb = nbformat.read(f, as_version=4)

    client = NotebookClient(nb, timeout=1200, kernel_name="python3")
    client.execute()

    executed_path = OUTPUTS / "sp500_bonds_analysis.executed.ipynb"
    with executed_path.open("w", encoding="utf-8") as f:
        nbformat.write(nb, f)
    return executed_path


def export_html(executed_notebook_path: Path) -> Path:
    html_exporter = HTMLExporter()
    body, _ = html_exporter.from_filename(str(executed_notebook_path))
    html_path = OUTPUTS / "sp500_bonds_analysis.html"
    html_path.write_text(body, encoding="utf-8")
    return html_path


def main() -> None:
    executed = execute_notebook()
    html = export_html(executed)
    print(f"Executed notebook: {executed}")
    print(f"HTML report: {html}")


if __name__ == "__main__":
    main()
