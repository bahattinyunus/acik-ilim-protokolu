#!/usr/bin/env python3
"""Açık İlim Protokolü — Kampüs Açık Arşivi Oluşturucu (CLI).

`sablonlar/bolum-acik-arsiv/` şablonunu temel alarak herhangi bir üniversite
bölümü için kullanıma hazır, CC BY-SA 4.0 lisanslı açık ders ve sınav arşivi
deposu oluşturur.

Kullanım örnekleri:
  python araclar/arsiv-olustur.py \
      --universite "İstanbul Teknik Üniversitesi" \
      --bolum "Bilgisayar Mühendisliği" \
      --cikti ./itu-bm-acik-arsiv

  python araclar/arsiv-olustur.py \
      -u "ODTÜ" -b "Elektrik-Elektronik Mühendisliği" \
      -o ./odtu-eem --sinif-sayisi 4 \
      --ders "1:Devre Analizi" --ders "2:Sinyaller ve Sistemler"
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
import unicodedata
from pathlib import Path

REPO_KOK = Path(__file__).resolve().parent.parent
SABLON_DIZINI = REPO_KOK / "sablonlar" / "bolum-acik-arsiv"
LISANS_DOSYASI = REPO_KOK / "LICENSE"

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


def slugify(metin: str) -> str:
    """Türkçe karakterleri küçük harf ASCII ve tire biçimine dönüştürür."""
    cevrildi = metin.translate(TURKCE_HARITA)
    normalize = unicodedata.normalize("NFKD", cevrildi).encode("ascii", "ignore").decode("ascii")
    kucuk = normalize.lower()
    temiz = re.sub(r"[^a-z0-9]+", "-", kucuk).strip("-")
    return temiz or "isimsiz"


def ders_ekle(hedef_kok: Path, sinif: int, ders_adi: str) -> Path:
    """Belirtilen sınıf altında standart ders klasör yapısını oluşturur."""
    ders_slug = slugify(ders_adi)
    ders_dizini = hedef_kok / f"{sinif}-sinif" / ders_slug
    for alt in ("ders-notlari", "cikmis-sorular", "cozumler"):
        (ders_dizini / alt).mkdir(parents=True, exist_ok=True)
        gitkeep = ders_dizini / alt / ".gitkeep"
        if not any((ders_dizini / alt).iterdir()):
            gitkeep.touch()

    readme = ders_dizini / "README.md"
    if not readme.exists():
        readme.write_text(
            f"# {ders_adi}\n\n"
            f"- **Sınıf:** {sinif}. Sınıf\n"
            f"- **Klasörler:** `ders-notlari/`, `cikmis-sorular/`, `cozumler/`\n\n"
            f"> Katkı göndermeden önce kök dizindeki [CONTRIBUTING.md](../../CONTRIBUTING.md) "
            f"rehberini inceleyebilirsiniz.\n",
            encoding="utf-8",
        )
    return ders_dizini


def katalog_tablosu_uret(hedef_kok: Path) -> str:
    """Oluşturulan arşiv için Markdown ders kataloğu tablosu üretir."""
    satirlar = [
        "| Sınıf | Ders | Ders Notu | Sınav Özeti | Çözüm |",
        "| :--- | :--- | :---: | :---: | :---: |",
    ]
    sinif_dizinleri = sorted(
        (d for d in hedef_kok.iterdir() if d.is_dir() and re.fullmatch(r"\d+-sinif", d.name)),
        key=lambda d: int(d.name.split("-")[0]),
    )
    ders_sayisi = 0
    for sinif_dir in sinif_dizinleri:
        sinif_no = sinif_dir.name.split("-")[0]
        for ders_dir in sorted(d for d in sinif_dir.iterdir() if d.is_dir()):
            not_say = _md_say(ders_dir / "ders-notlari")
            sinav_say = _md_say(ders_dir / "cikmis-sorular")
            cozum_say = _md_say(ders_dir / "cozumler")
            etiket = ders_dir.name.replace("-", " ").title()
            baglanti = f"{sinif_dir.name}/{ders_dir.name}/"
            satirlar.append(
                f"| {sinif_no}. Sınıf | [{etiket}]({baglanti}) | {not_say} | {sinav_say} | {cozum_say} |"
            )
            ders_sayisi += 1

    if ders_sayisi == 0:
        return "_Henüz ders eklenmedi. Yeni ders klasörleri ekleyip `python araclar/katalog-guncelle.py` çalıştırabilirsiniz._"
    return "\n".join(satirlar)


def _md_say(dizin: Path) -> int:
    if not dizin.is_dir():
        return 0
    return sum(1 for p in dizin.glob("*.md") if p.name.lower() != "readme.md")


def arsiv_olustur(
    universite: str,
    bolum: str,
    cikti: Path,
    sinif_sayisi: int = 4,
    dersler: list[tuple[int, str]] | None = None,
    ornekleri_koru: bool = False,
    uzerine_yaz: bool = False,
) -> Path:
    """Yeni bir kampüs açık arşivi dizini oluşturur."""
    if not SABLON_DIZINI.is_dir():
        raise FileNotFoundError(f"Şablon dizini bulunamadı: {SABLON_DIZINI}")

    if cikti.exists():
        if not uzerine_yaz:
            raise FileExistsError(
                f"Hedef dizin zaten var: {cikti} (üzerine yazmak için --uzerine-yaz kullanın)"
            )
        shutil.rmtree(cikti)

    shutil.copytree(
        SABLON_DIZINI,
        cikti,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*.pyo"),
    )

    if not ornekleri_koru:
        for sinif_dir in list(cikti.glob("*-sinif")):
            if sinif_dir.is_dir():
                shutil.rmtree(sinif_dir)

    for sinif in range(1, max(1, sinif_sayisi) + 1):
        sinif_dir = cikti / f"{sinif}-sinif"
        sinif_dir.mkdir(exist_ok=True)
        sinif_readme = sinif_dir / "README.md"
        if not sinif_readme.exists():
            sinif_readme.write_text(
                f"# {sinif}. Sınıf Dersleri\n\n"
                f"Her ders için küçük harf ASCII adla klasör açın "
                f"(örn. `ders-adi/ders-notlari/`, `cikmis-sorular/`, `cozumler/`).\n",
                encoding="utf-8",
            )

    for sinif, ders_adi in dersler or []:
        ders_ekle(cikti, sinif, ders_adi)

    if LISANS_DOSYASI.is_file():
        shutil.copy2(LISANS_DOSYASI, cikti / "LICENSE")

    readme_yolu = cikti / "README.md"
    if readme_yolu.is_file():
        icerik = readme_yolu.read_text(encoding="utf-8")
        icerik = icerik.replace("[Üniversite Adı]", universite).replace("[Bölüm Adı]", bolum)
        tablo = katalog_tablosu_uret(cikti)
        if "<!-- KATALOG:BASLA -->" in icerik and "<!-- KATALOG:BITIS -->" in icerik:
            icerik = re.sub(
                r"<!-- KATALOG:BASLA -->.*?<!-- KATALOG:BITIS -->",
                f"<!-- KATALOG:BASLA -->\n{tablo}\n<!-- KATALOG:BITIS -->",
                icerik,
                flags=re.DOTALL,
            )
        readme_yolu.write_text(icerik, encoding="utf-8")

    return cikti


def ders_argumani_coz(deger: str) -> tuple[int, str]:
    """'1:Algoritma ve Programlama' biçimindeki argümanı ayrıştırır."""
    if ":" not in deger:
        raise argparse.ArgumentTypeError(
            f"Geçersiz ders biçimi: '{deger}'. Beklenen biçim: 'SINIF:Ders Adı' (örn. '1:Matematik I')"
        )
    sinif_str, ders_adi = deger.split(":", 1)
    try:
        sinif = int(sinif_str.strip())
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"Sınıf numarası tam sayı olmalıdır: '{sinif_str}'") from exc
    if sinif < 1 or sinif > 8:
        raise argparse.ArgumentTypeError("Sınıf numarası 1 ile 8 arasında olmalıdır.")
    ders_adi = ders_adi.strip()
    if not ders_adi:
        raise argparse.ArgumentTypeError("Ders adı boş olamaz.")
    return sinif, ders_adi


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Açık İlim Protokolü şablonundan yeni bir bölüm açık arşivi oluşturur."
    )
    parser.add_argument("-u", "--universite", required=True, help="Üniversite adı")
    parser.add_argument("-b", "--bolum", required=True, help="Bölüm veya program adı")
    parser.add_argument(
        "-o",
        "--cikti",
        type=Path,
        default=None,
        help="Oluşturulacak hedef klasör yolu (varsayılan: ./<bolum-slug>-acik-arsiv)",
    )
    parser.add_argument(
        "--sinif-sayisi",
        type=int,
        default=4,
        help="Oluşturulacak sınıf klasörü sayısı (varsayılan: 4)",
    )
    parser.add_argument(
        "--ders",
        action="append",
        type=ders_argumani_coz,
        default=[],
        help="Eklenecek ders ('SINIF:Ders Adı', birden fazla kez kullanılabilir)",
    )
    parser.add_argument(
        "--ornekleri-koru",
        action="store_true",
        help="Şablondaki örnek 1-sinif/2-sinif derslerini korur",
    )
    parser.add_argument(
        "--uzerine-yaz",
        action="store_true",
        help="Hedef klasör zaten varsa silip yeniden oluşturur",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    hedef = args.cikti or Path(f"{slugify(args.bolum)}-acik-arsiv")
    try:
        olusturulan = arsiv_olustur(
            universite=args.universite,
            bolum=args.bolum,
            cikti=hedef,
            sinif_sayisi=args.sinif_sayisi,
            dersler=args.ders,
            ornekleri_koru=args.ornekleri_koru,
            uzerine_yaz=args.uzerine_yaz,
        )
    except (FileExistsError, FileNotFoundError) as hata:
        print(f"Hata: {hata}", file=sys.stderr)
        return 1

    print(f"Açık arşiv oluşturuldu: {olusturulan.resolve()}")
    print("Sonraki adımlar:")
    print(f"  cd {olusturulan}")
    print("  git init && git add . && git commit -m \"Ekle: Bölüm açık arşivi başlatıldı\"")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
