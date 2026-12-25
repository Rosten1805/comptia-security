"""Genera un PDF compacto por dominio a partir de las hojas de repaso de repaso/*.md.

Uso: python scripts/build_repaso.py
Requiere pandoc y Google Chrome (o Microsoft Edge).
"""
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "repaso"
CSS = Path(__file__).resolve().parent / "repaso.css"
BROWSERS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]


def main():
    browser = next((b for b in BROWSERS if Path(b).exists()), None) or shutil.which("chrome")
    if not browser:
        raise SystemExit("No se encontró Chrome ni Edge.")
    for md in sorted(SRC.glob("dominio-*.md")):
        pdf = md.with_suffix(".pdf")
        with tempfile.TemporaryDirectory(dir=SRC) as tmp:
            html = Path(tmp, "out.html")
            subprocess.run(
                ["pandoc", str(md), "-f", "markdown+lists_without_preceding_blankline", "-t", "html5", "-s",
                 "--embed-resources", "--css", str(CSS), "--metadata", f"pagetitle={md.stem}", "-o", str(html)],
                check=True,
            )
            subprocess.run(
                [browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                 f"--print-to-pdf={pdf}", html.as_uri()],
                check=True, capture_output=True,
            )
        print(pdf.relative_to(ROOT))


if __name__ == "__main__":
    main()
