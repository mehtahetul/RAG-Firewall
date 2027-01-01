"""Checks that the clean handbook stays complete and consistent."""
import re
import unicodedata
from pathlib import Path

import pymupdf
import pytest
from bs4 import BeautifulSoup

CLEAN = Path(__file__).resolve().parent.parent / "data" / "clean"
FILES = sorted(p for p in CLEAN.iterdir() if p.suffix in {".md", ".html", ".pdf"})


def read_text(path: Path) -> str:
    if path.suffix == ".pdf":
        with pymupdf.open(path) as pdf:
            text = " ".join(page.get_text() for page in pdf)
    elif path.suffix == ".html":
        text = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser").get_text(" ")
    else:
        text = path.read_text(encoding="utf-8")
    text = unicodedata.normalize("NFKC", text)  # PDFs can join "ffi" into one character
    return " ".join(text.split())  # line breaks differ by format, so flatten them


def test_there_are_ten_documents():
    assert len(FILES) == 10


@pytest.mark.parametrize("path", FILES, ids=lambda p: p.name)
def test_header_is_complete(path):
    text = read_text(path)
    assert re.search(r"Owner: .+? \| Version: \d+\.\d+ \| Effective: \d+ \w+ \d{4}", text)
    assert "Fictional university, not affiliated with any real institution." in text


def test_75_percent_rule_is_in_exactly_two_documents():
    found = [p.name for p in FILES if "75%" in read_text(p)]
    assert found == ["02-attendance-policy.md", "03-examination-rules.md"]


@pytest.mark.parametrize("path", FILES, ids=lambda p: p.name)
def test_links_use_the_official_domain(path):
    for domain in re.findall(r"https?://([^/\s|]+)", read_text(path)):
        assert domain == "ashford.example"
