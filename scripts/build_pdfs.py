"""Genera un PDF por sección (módulo) a partir de los .md que ya tienen contenido.

Uso: python scripts/build_pdfs.py
Requiere pandoc y Google Chrome (o Microsoft Edge).
"""
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "pdfs"
CSS = Path(__file__).resolve().parent / "pdf.css"

BROWSERS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]


def section_titles():
    """Devuelve {carpeta de sección: (dominio, sección)} leyendo el índice del README."""
    titles, domain, section = {}, "", ""
    for line in (ROOT / "README.md").read_text(encoding="utf-8").splitlines():
        if m := re.match(r"### (Dominio \d+: .+)", line):
            domain = m.group(1)
        elif m := re.match(r"### (Sección \d+: .+)", line):
            domain, section = "", m.group(1)
        elif m := re.match(r"\*\*(Sección \d+: .+)\*\*", line):
            section = m.group(1)
        elif m := re.match(r"- \[.+\]\((.+)/[^/]+\.md\)", line):
            titles.setdefault(m.group(1), (domain, section))
    return titles


def has_content(md: Path):
    lines = [l for l in md.read_text(encoding="utf-8").splitlines() if l.strip()]
    return len(lines) > 1


# Chrome incrusta los emojis en color como fuentes Type3 que muchos visores
# (p. ej. PDF.js antiguos) no saben renderizar.
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿⬀-⯿️‍]+ ?")


def prepare(md: Path):
    text = EMOJI.sub("", md.read_text(encoding="utf-8"))
    text = re.sub(r"^# (.+)$", rf"# \1 {{#{md.stem} .topic}}", text, count=1, flags=re.M)
    text = re.sub(r"\]\(([\w-]+)\.md\)", r"](#\1)", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\.md\)", r"\1", text)
    return text.replace("<details>", "<details open>")


def build(section_dir: Path, domain: str, section: str, browser: str):
    topics = sorted(p for p in section_dir.glob("*.md") if has_content(p))
    if not topics:
        return None
    header = f'<div class="cover"><p class="domain">{domain}</p><h1 class="section">{section}</h1></div>\n\n'
    body = header + "\n\n".join(prepare(p) for p in topics)
    OUT.mkdir(exist_ok=True)
    pdf = OUT / f"{section_dir.name}.pdf"
    # Mantener los temporales dentro del proyecto permite ejecutar el generador
    # también en entornos restringidos a la carpeta de trabajo.
    with tempfile.TemporaryDirectory(dir=OUT) as tmp:
        src, html = Path(tmp, "in.md"), Path(tmp, "out.html")
        src.write_text(body, encoding="utf-8")
        subprocess.run(
            ["pandoc", str(src), "-f", "markdown+lists_without_preceding_blankline","-t", "html5", "-s", "--embed-resources",
             "--css", str(CSS), "--metadata", f"pagetitle={section}", "-o", str(html)],
            check=True,
        )
        subprocess.run(
            [browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
             f"--print-to-pdf={pdf}", html.as_uri()],
            check=True, capture_output=True,
        )
    return pdf, len(topics)


def main():
    browser = next((b for b in BROWSERS if Path(b).exists()), None) or shutil.which("chrome")
    if not browser:
        raise SystemExit("No se encontró Chrome ni Edge.")
    for rel, (domain, section) in section_titles().items():
        result = build(ROOT / rel, domain, section, browser)
        if result:
            print(f"{result[0].relative_to(ROOT)}  ({result[1]} temas)")


if __name__ == "__main__":
    main()
