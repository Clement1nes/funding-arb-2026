"""README.md -> funding-arb-2026.pdf (Markdown to HTML, printed by headless Chrome or Edge).

    python make_pdf.py
"""
import subprocess
import sys
from pathlib import Path

import markdown

HERE = Path(__file__).resolve().parent
BROWSERS = [r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"]
RUNNING_HEAD = "Funding Rate Dispersion Across Perpetual Futures Venues"
CSS = """
@page { size: A4; margin: 25mm 24mm 24mm;
        @top-right { content: "%s"; font: italic 8.5pt "Times New Roman", serif; color: #444; }
        @bottom-center { content: counter(page); font: 9pt "Times New Roman", serif; } }
@page :first { @top-right { content: ""; } }
body { font: 11pt/1.42 "Times New Roman", Times, serif; color: #000; text-align: justify; hyphens: auto; }
h1 { font-size: 19pt; font-weight: bold; text-align: center; margin: 26pt 0 8pt; line-height: 1.2; }
h1 + p { text-align: center; font-size: 12pt; font-style: italic; margin: 0; }
h1 + p + p { text-align: center; font-size: 10.5pt; margin: 6pt 0 22pt; }
h2 { font-size: 11.5pt; font-weight: bold; text-transform: uppercase; letter-spacing: 0.04em; margin: 18pt 0 5pt;
     break-after: avoid; }
h3 { font-size: 11pt; font-weight: normal; font-style: italic; margin: 11pt 0 3pt; break-after: avoid; }
h2:first-of-type { text-align: center; text-transform: none; letter-spacing: 0; }
h2:first-of-type + p { margin: 0 9mm 4pt; font-size: 10.5pt; }
p { margin: 0 0 6pt; }
ol { margin: 4pt 0 8pt; padding-left: 16pt; }
li { margin: 0 0 3pt; }
img { max-width: 92%%; display: block; margin: 2pt auto 3pt; }
p:has(> img) { margin: 0; break-inside: avoid; break-before: avoid; break-after: avoid; }
p:has(> strong:only-child) { font-size: 10.5pt; text-align: left; margin: 12pt 0 3pt; break-after: avoid; }
p:has(> em:only-child) { font-size: 9pt; text-align: left; margin: 2pt 0 12pt; }
table { border-collapse: collapse; margin: 2pt auto 3pt; font-size: 10pt; break-inside: avoid; text-align: left;
        border-top: 1.2pt solid #000; border-bottom: 1.2pt solid #000; }
th { border-bottom: 0.6pt solid #000; font-weight: bold; padding: 3pt 9pt; vertical-align: bottom; }
td { padding: 2pt 9pt; vertical-align: top; }
table { hyphens: manual; }
td:first-child { white-space: nowrap; }
code { font: 8.5pt "Courier New", monospace; overflow-wrap: anywhere; }
hr { border: 0; border-top: 0.6pt solid #000; margin: 16pt 0 8pt; }
hr + p { font-size: 9pt; }
""" % RUNNING_HEAD


def main():
    body = markdown.markdown((HERE / "README.md").read_text(encoding="utf-8"), extensions=["tables", "sane_lists"])
    html = HERE / "_report.html"
    html.write_text(f"<!doctype html><html lang='en'><meta charset='utf-8'><title>{RUNNING_HEAD}</title>"
                    f"<style>{CSS}</style>{body}</html>", encoding="utf-8")
    browser = next((b for b in BROWSERS if Path(b).exists()), None)
    if not browser:
        sys.exit("no Chrome or Edge found")
    out = HERE / "funding-arb-2026.pdf"
    subprocess.run([browser, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={out}",
                    html.as_uri()], check=True, capture_output=True, timeout=120)
    html.unlink()
    print(out, out.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
