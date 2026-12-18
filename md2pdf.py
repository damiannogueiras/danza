#!/usr/bin/env python3
"""Convert a Markdown file to PDF using local libraries (no AI tokens)."""
import sys
import markdown
from weasyprint import HTML, CSS

def main():
    if len(sys.argv) < 3 or len(sys.argv) > 4:
        print("Uso: md2pdf.py <input.md> <output.pdf> [style.css]", file=sys.stderr)
        sys.exit(1)
    src, out = sys.argv[1], sys.argv[2]
    css_path = sys.argv[3] if len(sys.argv) == 4 else None

    with open(src, encoding="utf-8") as f:
        md = f.read()
    html = markdown.markdown(
        md, extensions=["tables", "fenced_code", "toc", "attr_list"]
    )

    styles = []
    if css_path:
        styles.append(CSS(filename=css_path))
    HTML(string=html).write_pdf(out, stylesheets=styles)
    print("OK:", out)

if __name__ == "__main__":
    main()
