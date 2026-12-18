#!/usr/bin/env python3
"""Açık İlim Protokolü — Depo ve Kampüs Arşivi Doğrulama Aracı.

Hem ana protokol deposunu (`--repo`) hem de şablondan türetilmiş bir kampüs
açık arşivini (`--arsiv`) aşağıdaki kurallara göre denetler:
  1. Zorunlu yönetişim dosyalarının varlığı (README.md, CONTRIBUTING.md, LICENSE)
  2. Markdown dosyalarındaki göreli dosya/görsel bağlantılarının geçerliliği
  3. Kampüs arşivlerinde dosya adlandırma kurallarına uyum (ASCII, küçük harf, tire)

Kullanım:
  python araclar/arsiv-dogrula.py --repo
  python araclar/arsiv-dogrula.py --arsiv ./sablonlar/bolum-acik-arsiv
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote

BAGLANTI_DESENI = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
DERS_NOTU_DESENI = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
SINAV_DESENI = re.compile(r"^\d{4}-(guz|bahar|yaz)-(vize|final|butunleme|quiz|mazeret)\.md$")
COZUM_DESENI = re.compile(r"^\d{4}-(guz|bahar|yaz)-(vize|final|butunleme|quiz|mazeret)-cozum\.md$")

HARIC_DIZINLER = {".git", "__pycache__", ".venv", "venv", "node_modules"}


def kod_bloklarini_cikar(icerik: str) -> str:
    """Üç tırnaklı (```) kod bloklarını bağlantı taramasından hariç tutar."""
    satirlar = icerik.splitlines()
    sonuc: list[str] = []
    kod_icinde = False
    for satir in satirlar:
        if satir.lstrip().startswith("```"):
            kod_icinde = not kod_icinde
            continue
        if not kod_icinde:
            sonuc.append(satir)
    return "\n".join(sonuc)


def markdown_baglantilarini_dogrula(
    kok: Path,
    haric_alt_dizinler: set[Path] | None = None,
) -> list[str]:
    """Kök altındaki tüm Markdown dosyalarındaki göreli bağlantıları kontrol eder."""
    hatalar: list[str] = []
    haric_mutlak = {p.resolve() for p in (haric_alt_dizinler or set())}

    for md_dosya in sorted(kok.rglob("*.md")):
        if any(parca in HARIC_DIZINLER for parca in md_dosya.parts):
            continue
        cozulmus = md_dosya.resolve()
        if any(h in cozulmus.parents for h in haric_mutlak):
            continue

        icerik = kod_bloklarini_cikar(md_dosya.read_text(encoding="utf-8"))
        for eslesme in BAGLANTI_DESENI.finditer(icerik):
            hedef = eslesme.group(1).strip()
            if (
                hedef.startswith(("http://", "https://", "mailto:", "tel:", "#"))
                or not hedef
            ):
                continue
            yol_parca = unquote(hedef.split("#", 1)[0])
            if not yol_parca:
                continue
            aday = (md_dosya.parent / yol_parca).resolve()
            if not aday.exists():
                goreli = md_dosya.relative_to(kok)
                hatalar.append(f"Kırık bağlantı: {goreli} -> {hedef}")
    return hatalar


def adlandirma_dogrula(arsiv_kok: Path) -> list[str]:
    """Kampüs arşivindeki sınıf/ders dosyalarının adlandırma kurallarını denetler."""
    hatalar: list[str] = []
    for sinif_dir in sorted(arsiv_kok.glob("*-sinif")):
        if not sinif_dir.is_dir():
            continue
        for ders_dir in sorted(d for d in sinif_dir.iterdir() if d.is_dir()):
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", ders_dir.name):
                hatalar.append(
                    f"Geçersiz ders klasör adı (küçük harf ASCII/tire beklenir): "
                    f"{ders_dir.relative_to(arsiv_kok)}"
                )
            for alt_ad, desen, aciklama in (
                ("ders-notlari", DERS_NOTU_DESENI, "küçük harf ASCII ve tire (örn. hafta-01-giris.md)"),
                ("cikmis-sorular", SINAV_DESENI, "YYYY-<guz|bahar|yaz>-<vize|final|butunleme>.md"),
                ("cozumler", COZUM_DESENI, "YYYY-<donem>-<sinav>-cozum.md"),
            ):
                alt_dir = ders_dir / alt_ad
                if not alt_dir.is_dir():
                    continue
                for dosya in sorted(alt_dir.glob("*.md")):
                    if dosya.name.lower() == "readme.md":
                        continue
                    if not desen.fullmatch(dosya.name):
                        hatalar.append(
                            f"Adlandırma uyuşmazlığı: {dosya.relative_to(arsiv_kok)} "
                            f"(beklenen: {aciklama})"
                        )
    return hatalar


def zorunlu_dosyalari_dogrula(kok: Path, zorunlular: tuple[str, ...]) -> list[str]:
    hatalar: list[str] = []
    for ad in zorunlular:
        if not (kok / ad).exists():
            hatalar.append(f"Eksik zorunlu dosya: {ad}")
    return hatalar


def repo_dogrula(kok: Path) -> list[str]:
    hatalar: list[str] = []
    hatalar.extend(
        zorunlu_dosyalari_dogrula(
            kok,
            ("README.md", "LICENSE", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "CITATION.cff"),
        )
    )
    hatalar.extend(markdown_baglantilarini_dogrula(kok))
    sablon = kok / "sablonlar" / "bolum-acik-arsiv"
    if sablon.is_dir():
        hatalar.extend(adlandirma_dogrula(sablon))
    return hatalar


def arsiv_dogrula(arsiv_kok: Path, lisans_zorunlu: bool = True) -> list[str]:
    hatalar: list[str] = []
    zorunlular = ["README.md", "CONTRIBUTING.md"]
    if lisans_zorunlu:
        zorunlular.append("LICENSE")
    hatalar.extend(zorunlu_dosyalari_dogrula(arsiv_kok, tuple(zorunlular)))
    hatalar.extend(markdown_baglantilarini_dogrula(arsiv_kok))
    hatalar.extend(adlandirma_dogrula(arsiv_kok))
    return hatalar


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Markdown bağlantılarını ve arşiv yapısını doğrular.")
    grup = parser.add_mutually_exclusive_group(required=True)
    grup.add_argument("--repo", action="store_true", help="Ana Açık İlim Protokolü deposunu doğrula")
    grup.add_argument("--arsiv", type=Path, help="Belirtilen kampüs açık arşivi klasörünü doğrula")
    parser.add_argument(
        "--kok",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="--repo için depo kök dizini (varsayılan: bu betiğin üst dizini)",
    )
    parser.add_argument(
        "--lisans-opsiyonel",
        action="store_true",
        help="Şablon dizini denetlenirken LICENSE dosyasını zorunlu tutmaz",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.repo:
        hatalar = repo_dogrula(args.kok.resolve())
        hedef_etiket = str(args.kok.resolve())
    else:
        hedef = args.arsiv.resolve()
        if not hedef.is_dir():
            print(f"Hata: Klasör bulunamadı: {hedef}", file=sys.stderr)
            return 1
        hatalar = arsiv_dogrula(hedef, lisans_zorunlu=not args.lisans_opsiyonel)
        hedef_etiket = str(hedef)

    if hatalar:
        print(f"Doğrulama başarısız ({len(hatalar)} sorun) — {hedef_etiket}", file=sys.stderr)
        for hata in hatalar:
            print(f"  - {hata}", file=sys.stderr)
        return 1

    print(f"Doğrulama başarılı: 0 sorun — {hedef_etiket}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
