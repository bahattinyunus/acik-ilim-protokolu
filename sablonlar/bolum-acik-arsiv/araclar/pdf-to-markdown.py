#!/usr/bin/env python3
"""PDF ders notlarını veya sınav özetlerini temiz Markdown taslağına çevirir.

Desteklenen arka uçlar (kurulu olan ilki kullanılır):
  - pymupdf (fitz): pip install pymupdf
  - pypdf:          pip install pypdf

Kullanım örnekleri:
  python pdf-to-markdown.py notlar.pdf
  python pdf-to-markdown.py notlar.pdf -o hafta-01.md --title "Hafta 01 Notları"
  python pdf-to-markdown.py ./pdf-klasoru/ -o ./markdown-cikti/ --recursive --slugify
  python pdf-to-markdown.py ./pdf-klasoru/ --dry-run
"""

from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from pathlib import Path

TURKCE_HARITA = str.maketrans(
    {
        "ç": "c",
        "Ç": "c",
        "ğ": "g",
        "Ğ": "g",
        "ı": "i",
        "I": "i",
        "İ": "i",
        "ö": "o",
        "Ö": "o",
        "ş": "s",
        "Ş": "s",
        "ü": "u",
        "Ü": "u",
    }
)


def slugify_stem(stem: str) -> str:
    """Dosya adını küçük harf ASCII ve tire biçimine çevirir."""
    cevrildi = stem.translate(TURKCE_HARITA)
    normalize = unicodedata.normalize("NFKD", cevrildi).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]+", "-", normalize.lower()).strip("-") or "belge"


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


def render_markdown(
    pages: list[str],
    source_name: str,
    title: str | None = None,
    page_headers: bool = True,
) -> str:
    heading = title or Path(source_name).stem.replace("-", " ").replace("_", " ").strip().title()

    sections: list[str] = [f"# {heading}\n"]
    sections.append(f"> Kaynak dosya: `{source_name}`\n")

    for index, raw_page in enumerate(pages, start=1):
        cleaned = clean_page_text(raw_page)
        if not cleaned:
            continue
        if page_headers and len(pages) > 1:
            sections.append(f"## Sayfa {index}\n")
        sections.append(cleaned + "\n")

    return "\n".join(sections).rstrip() + "\n"


def convert_pdf(
    pdf_path: Path,
    output_path: Path,
    title: str | None = None,
    page_headers: bool = True,
    dry_run: bool = False,
) -> None:
    if dry_run:
        print(f"[Önizleme] {pdf_path} -> {output_path}")
        return
    pages = extract_pages(pdf_path)
    content = render_markdown(pages, pdf_path.name, title=title, page_headers=page_headers)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(content, encoding="utf-8")
    print(f"Dönüştürüldü: {pdf_path} -> {output_path} ({len(pages)} sayfa)")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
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
    parser.add_argument(
        "--recursive",
        action="store_true",
        help="Klasör girişinde alt klasörlerdeki PDF dosyalarını da tarar",
    )
    parser.add_argument(
        "--slugify",
        action="store_true",
        help="Çıktı dosya adını küçük harf ASCII ve tire biçimine çevirir",
    )
    parser.add_argument(
        "--no-page-headers",
        action="store_true",
        help="Çok sayfalı PDF'lerde '## Sayfa N' başlıklarını eklemez",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Dosya yazmadan yalnızca dönüştürülecek hedefleri listeler",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    input_path: Path = args.input

    if not input_path.exists():
        print(f"Hata: Yol bulunamadı: {input_path}", file=sys.stderr)
        sys.exit(1)

    page_headers = not args.no_page_headers

    if input_path.is_dir():
        pdf_files = sorted(input_path.rglob("*.pdf") if args.recursive else input_path.glob("*.pdf"))
        if not pdf_files:
            print(f"Uyarı: Klasörde PDF dosyası bulunamadı: {input_path}", file=sys.stderr)
            sys.exit(0)
        out_dir = args.output or input_path
        for pdf_file in pdf_files:
            stem = slugify_stem(pdf_file.stem) if args.slugify else pdf_file.stem
            goreli_ebeveyn = pdf_file.parent.relative_to(input_path)
            hedef = out_dir / goreli_ebeveyn / f"{stem}.md"
            convert_pdf(pdf_file, hedef, page_headers=page_headers, dry_run=args.dry_run)
    else:
        if args.output:
            output_path = args.output
        else:
            stem = slugify_stem(input_path.stem) if args.slugify else input_path.stem
            output_path = input_path.with_name(f"{stem}.md")
        convert_pdf(
            input_path,
            output_path,
            title=args.title,
            page_headers=page_headers,
            dry_run=args.dry_run,
        )


if __name__ == "__main__":
    main()
