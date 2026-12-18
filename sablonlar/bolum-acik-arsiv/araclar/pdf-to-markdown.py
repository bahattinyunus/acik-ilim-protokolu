#!/usr/bin/env python3
"""PDF ders notlarını veya sınav özetlerini temiz Markdown taslağına çevirir.

Desteklenen arka uçlar (kurulu olan ilki kullanılır):
  - pymupdf (fitz): pip install pymupdf
  - pypdf:          pip install pypdf

Kullanım örnekleri:
  python pdf-to-markdown.py notlar.pdf
  python pdf-to-markdown.py notlar.pdf -o hafta-01.md --title "Hafta 01 Notları"
  python pdf-to-markdown.py ./pdf-klasoru/ -o ./markdown-cikti/
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


def extract_text_pymupdf(pdf_path: Path) -> list[str]:
    import fitz  # type: ignore

    pages: list[str] = []
    with fitz.open(pdf_path) as doc:
        for page in doc:
            pages.append(page.get_text("text") or "")
    return pages


def extract_text_pypdf(pdf_path: Path) -> list[str]:
    from pypdf import PdfReader  # type: ignore

    reader = PdfReader(str(pdf_path))
    return [(page.extract_text() or "") for page in reader.pages]


def extract_pages(pdf_path: Path) -> list[str]:
    for extractor in (extract_text_pymupdf, extract_text_pypdf):
        try:
            return extractor(pdf_path)
        except ImportError:
            continue
    print(
        "Hata: PDF okumak için 'pymupdf' veya 'pypdf' kütüphanesi kurulu olmalıdır.\n"
        "Kurulum: pip install pypdf   (veya: pip install pymupdf)",
        file=sys.stderr,
    )
    sys.exit(1)


def clean_page_text(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    # Satır sonundaki gereksiz boşlukları temizle
    lines = [line.rstrip() for line in text.split("\n")]
    cleaned = "\n".join(lines)
    # Üç ve daha fazla ardışık boş satırı ikiye indir
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    return cleaned.strip()


def convert_pdf(pdf_path: Path, output_path: Path, title: str | None = None) -> None:
    pages = extract_pages(pdf_path)
    heading = title or pdf_path.stem.replace("-", " ").replace("_", " ").strip().title()

    sections: list[str] = [f"# {heading}\n"]
    sections.append(f"> Kaynak dosya: `{pdf_path.name}`\n")

    for index, raw_page in enumerate(pages, start=1):
        cleaned = clean_page_text(raw_page)
        if not cleaned:
            continue
        if len(pages) > 1:
            sections.append(f"## Sayfa {index}\n")
        sections.append(cleaned + "\n")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(sections).rstrip() + "\n", encoding="utf-8")
    print(f"Dönüştürüldü: {pdf_path} -> {output_path} ({len(pages)} sayfa)")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="PDF dosyalarını düzenli Markdown (.md) taslaklarına dönüştürür."
    )
    parser.add_argument("input", type=Path, help="PDF dosyası veya PDF içeren klasör")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
        help="Çıktı Markdown dosyası (veya klasör girişi için çıktı klasörü)",
    )
    parser.add_argument("--title", type=str, default=None, help="Markdown ana başlığı")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    input_path: Path = args.input

    if not input_path.exists():
        print(f"Hata: Yol bulunamadı: {input_path}", file=sys.stderr)
        sys.exit(1)

    if input_path.is_dir():
        pdf_files = sorted(input_path.glob("*.pdf"))
        if not pdf_files:
            print(f"Uyarı: Klasörde PDF dosyası bulunamadı: {input_path}", file=sys.stderr)
            sys.exit(0)
        out_dir = args.output or input_path
        for pdf_file in pdf_files:
            convert_pdf(pdf_file, out_dir / f"{pdf_file.stem}.md")
    else:
        output_path = args.output or input_path.with_suffix(".md")
        convert_pdf(input_path, output_path, title=args.title)


if __name__ == "__main__":
    main()
