from __future__ import annotations

from pathlib import Path

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas


def main() -> int:
    out = Path("tests/fixtures/sample_documents/with_images.pdf")
    out.parent.mkdir(parents=True, exist_ok=True)

    c = canvas.Canvas(str(out), pagesize=letter)
    w, h = letter

    c.setFont("Helvetica", 14)
    c.drawString(72, h - 72, "Day2 Ingestion Smoke PDF (with images)")

    # draw a simple rectangle as "image-like" content
    c.setStrokeColorRGB(1, 0, 0)
    c.rect(72, h - 200, 200, 100, stroke=1, fill=0)
    c.setFont("Helvetica", 10)
    c.drawString(72, h - 210, "[diagram] red box")

    c.showPage()
    c.save()

    print(f"generated: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
