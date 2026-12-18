#!/usr/bin/env python3
"""Kampüs açık arşivi README.md içindeki ders kataloğu tablosunu günceller.

README.md dosyasında `<!-- KATALOG:BASLA -->` ve `<!-- KATALOG:BITIS -->`
işaretçileri arasındaki alanı tarayıp her sınıf ve ders için dosya sayılarını
otomatik olarak günceller.

Kullanım:
  python araclar/katalog-guncelle.py
  python araclar/katalog-guncelle.py --kok ./baska-arsiv --kontrol
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

BASLA = "<!-- KATALOG:BASLA -->"
BITIS = "<!-- KATALOG:BITIS -->"


def _md_say(dizin: Path) -> int:
    if not dizin.is_dir():
        return 0
    return sum(1 for p in dizin.glob("*.md") if p.name.lower() != "readme.md")


def _ders_basligi(ders_dir: Path) -> str:
    readme = ders_dir / "README.md"
    if readme.is_file():
        for satir in readme.read_text(encoding="utf-8").splitlines():
            if satir.startswith("# "):
                return satir[2:].strip()
    return ders_dir.name.replace("-", " ").title()


def katalog_uret(kok: Path) -> str:
    satirlar = [
        "| Sınıf | Ders | Ders Notu | Sınav Özeti | Çözüm |",
        "| :--- | :--- | :---: | :---: | :---: |",
    ]
    siniflar = sorted(
        (d for d in kok.iterdir() if d.is_dir() and re.fullmatch(r"\d+-sinif", d.name)),
        key=lambda d: int(d.name.split("-")[0]),
    )
    toplam_ders = 0
    toplam_not = 0
    toplam_sinav = 0
    toplam_cozum = 0

    for sinif_dir in siniflar:
        sinif_no = sinif_dir.name.split("-")[0]
        for ders_dir in sorted(d for d in sinif_dir.iterdir() if d.is_dir()):
            not_say = _md_say(ders_dir / "ders-notlari")
            sinav_say = _md_say(ders_dir / "cikmis-sorular")
            cozum_say = _md_say(ders_dir / "cozumler")
            baslik = _ders_basligi(ders_dir)
            baglanti = f"{sinif_dir.name}/{ders_dir.name}/"
            satirlar.append(
                f"| {sinif_no}. Sınıf | [{baslik}]({baglanti}) | {not_say} | {sinav_say} | {cozum_say} |"
            )
            toplam_ders += 1
            toplam_not += not_say
            toplam_sinav += sinav_say
            toplam_cozum += cozum_say

    if toplam_ders == 0:
        return "_Henüz ders eklenmedi._"

    satirlar.append(
        f"| **Toplam** | **{toplam_ders} ders** | **{toplam_not}** | **{toplam_sinav}** | **{toplam_cozum}** |"
    )
    return "\n".join(satirlar)


def guncelle(kok: Path, sadece_kontrol: bool = False) -> bool:
    """README.md güncellendiyse (veya güncellenmesi gerekiyorsa) True döner."""
    readme = kok / "README.md"
    if not readme.is_file():
        raise FileNotFoundError(f"README.md bulunamadı: {readme}")

    mevcut = readme.read_text(encoding="utf-8")
    if BASLA not in mevcut or BITIS not in mevcut:
        raise ValueError(f"README.md içinde {BASLA} ve {BITIS} işaretçileri bulunamadı.")

    tablo = katalog_uret(kok)
    yeni = re.sub(
        rf"{re.escape(BASLA)}.*?{re.escape(BITIS)}",
        f"{BASLA}\n{tablo}\n{BITIS}",
        mevcut,
        flags=re.DOTALL,
    )
    if yeni == mevcut:
        return False
    if not sadece_kontrol:
        readme.write_text(yeni, encoding="utf-8")
    return True


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Arşiv README.md ders kataloğunu günceller.")
    parser.add_argument(
        "--kok",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Arşiv kök dizini",
    )
    parser.add_argument(
        "--kontrol",
        action="store_true",
        help="Dosyayı değiştirmeden güncel olup olmadığını denetler (CI için)",
    )
    args = parser.parse_args(argv)
    try:
        degisti = guncelle(args.kok.resolve(), sadece_kontrol=args.kontrol)
    except (FileNotFoundError, ValueError) as hata:
        print(f"Hata: {hata}", file=sys.stderr)
        return 1

    if args.kontrol and degisti:
        print("Katalog güncel değil. Lütfen `python araclar/katalog-guncelle.py` çalıştırın.", file=sys.stderr)
        return 1
    if degisti:
        print("Ders kataloğu güncellendi.")
    else:
        print("Ders kataloğu zaten güncel.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
