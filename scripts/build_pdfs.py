"""Build the two PDF handbook documents from their HTML sources."""
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "scripts" / "pdf_sources"
OUTPUT = ROOT / "data" / "clean"

PAGE = pymupdf.paper_rect("a4")
TEXT_AREA = PAGE + (56, 56, -56, -56)  # leaves a margin on every side


def build(source: Path) -> Path:
    target = OUTPUT / f"{source.stem}.pdf"
    story = pymupdf.Story(html=source.read_text(encoding="utf-8"))
    writer = pymupdf.DocumentWriter(str(target))
    more = True
    while more:  # one loop per page, until all the text is placed
        page = writer.begin_page(PAGE)
        more, _ = story.place(TEXT_AREA)
        story.draw(page)
        writer.end_page()
    writer.close()
    return target


if __name__ == "__main__":
    for source in sorted(SOURCES.glob("*.html")):
        print("Built", build(source).relative_to(ROOT))
