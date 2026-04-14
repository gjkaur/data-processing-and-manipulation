"""
Generate per-chapter README cheatsheets for Jake VanderPlas,
Python Data Science Handbook (O'Reilly). Run from repo root:
  python python-data-science-handbook/generate_chapter_readmes.py
"""
from __future__ import annotations

import re
from pathlib import Path

from detailed_bodies import CHAPTER_DETAIL

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "chapters"

PART_FOR_CH = (
    {1: "I", 2: "I", 3: "I"}
    | {i: "II" for i in range(4, 13)}
    | {i: "III" for i in range(13, 25)}
    | {i: "IV" for i in range(25, 37)}
    | {i: "V" for i in range(37, 51)}
)

PART_TITLES = {
    "I": "Jupyter: Beyond Normal Python",
    "II": "Introduction to NumPy",
    "III": "Data Manipulation with Pandas",
    "IV": "Visualization with Matplotlib",
    "V": "Machine Learning",
}


def clean_title(raw: str) -> str:
    t = raw.replace("\n", " ").replace("\r", " ")
    t = re.sub(r"NumPy.s", "NumPy's", t)
    t = re.sub(r"IPython.s", "IPython's", t)
    t = re.sub(r"O.sReilly", "O'Reilly", t)
    t = re.sub(r"Expectation.Maximization", "Expectation-Maximization", t)
    t = re.sub(r"Generalizing E.M", "Generalizing E-M", t)
    t = re.sub(r"M.bius", "Mobius", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t


def short_heading(title: str) -> str:
    return re.sub(r"^Chapter\s+\d+\.\s*", "", title).strip()


def slugify(chapter_num: int, title_line: str) -> str:
    # "Chapter 1. Getting Started..." -> ch01-getting-started-...
    rest = re.sub(r"^Chapter\s+\d+\.\s*", "", title_line, flags=re.I)
    rest = re.sub(r"[^\w\s-]", "", rest.lower())
    rest = re.sub(r"\s+", "-", rest.strip()).strip("-")
    return f"ch{chapter_num:02d}-{rest[:60].rstrip('-')}"


def chapter_titles_from_pdf() -> list[str]:
    from pypdf import PdfReader

    def get_title(item):
        if hasattr(item, "title"):
            return str(item.title)
        if isinstance(item, dict) and "/Title" in item:
            t = item["/Title"]
            return t.replace("\n", " ") if isinstance(t, str) else str(t)
        return None

    def walk(items, acc: list):
        if not isinstance(items, list):
            items = [items]
        for it in items:
            if isinstance(it, list):
                walk(it, acc)
            else:
                t = get_title(it)
                if t and re.match(r"^Chapter\s+\d+\.", t):
                    acc.append(t)
                if isinstance(it, list):
                    walk(it, acc)

    pdf_path = ROOT.parent / "Jake VanderPlas - Python Data Science Handbook.pdf"
    r = PdfReader(str(pdf_path))
    acc: list[str] = []
    for top in r.outline:
        walk(top, acc)
    seen = set()
    out = []
    for t in acc:
        ct = clean_title(t)
        if ct not in seen:
            seen.add(ct)
            out.append(ct)
    return out


def main() -> None:
    titles = chapter_titles_from_pdf()
    if len(titles) != 50:
        raise SystemExit(f"Expected 50 chapters from PDF, got {len(titles)}")

    OUT.mkdir(parents=True, exist_ok=True)
    index_lines = [
        "# Python Data Science Handbook - chapter cheatsheets",
        "",
        "Expanded study notes aligned with Jake VanderPlas, *Python Data Science Handbook* (O'Reilly). "
        "Each chapter README is meant to stand alone for review: goals, APIs, patterns, and common pitfalls. "
        "Worked examples and figures in the book are still worth reading when you need intuition or depth.",
        "",
        "## Chapters",
        "",
    ]

    missing = [n for n in range(1, 51) if n not in CHAPTER_DETAIL]
    if missing:
        raise SystemExit(f"CHAPTER_DETAIL missing chapters: {missing}")

    for i, raw_title in enumerate(titles, start=1):
        title = clean_title(raw_title)
        slug = slugify(i, title)
        ch_dir = OUT / slug
        ch_dir.mkdir(parents=True, exist_ok=True)
        part = PART_FOR_CH[i]
        part_title = PART_TITLES[part]
        detail = CHAPTER_DETAIL[i].strip()

        body = "\n".join(
            [
                f"# {title}",
                "",
                f"**Part {part}.** {part_title}",
                "",
                "**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).",
                "",
                detail,
                "",
                "---",
                "",
                "*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*",
                "",
            ]
        )
        (ch_dir / "README.md").write_text(body, encoding="utf-8")
        index_lines.append(
            f"- **{i}.** [{short_heading(title)}](./chapters/{slug}/README.md)"
        )

    index_lines.append("")
    (ROOT / "README.md").write_text("\n".join(index_lines), encoding="utf-8")
    print(f"Wrote {len(titles)} chapter README files under {OUT}")


if __name__ == "__main__":
    main()
