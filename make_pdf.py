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
CSS = """
@page { size: A4; margin: 18mm 16mm; }
body { font: 10.5pt/1.5 "Segoe UI", Arial, sans-serif; color: #191919; }
h1 { font-size: 21pt; margin: 0 0 8pt; }
h2 { font-size: 14pt; margin: 20pt 0 6pt; border-bottom: 1px solid #c2c2c2; padding-bottom: 3pt; break-after: avoid; }
p, li { margin: 4pt 0; }
img { max-width: 100%; display: block; margin: 8pt auto; break-inside: avoid; }
table { border-collapse: collapse; margin: 8pt 0; font-size: 9.5pt; break-inside: avoid; }
th, td { border: 1px solid #c2c2c2; padding: 3pt 7pt; text-align: left; vertical-align: top; }
th { background: #f3f3f3; }
code { font: 8.5pt Consolas, monospace; background: #f3f3f3; padding: 0 2pt; overflow-wrap: anywhere; }
hr { border: 0; border-top: 1px solid #c2c2c2; margin: 14pt 0; }
"""


def main():
    body = markdown.markdown((HERE / "README.md").read_text(encoding="utf-8"), extensions=["tables", "sane_lists"])
    html = HERE / "_report.html"
    html.write_text(f"<!doctype html><meta charset='utf-8'><title>Perp funding arbitrage in 2026</title>"
                    f"<style>{CSS}</style>{body}", encoding="utf-8")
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
