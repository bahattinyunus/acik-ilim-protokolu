"""Açık İlim Protokolü CLI araçları için birim testleri."""

from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path
from types import ModuleType

REPO_KOK = Path(__file__).resolve().parent.parent


def _yukle(ad: str, goreli_yol: str) -> ModuleType:
    yol = REPO_KOK / goreli_yol
    spec = importlib.util.spec_from_file_location(ad, yol)
    assert spec is not None and spec.loader is not None
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


olustur = _yukle("arsiv_olustur", "araclar/arsiv-olustur.py")
dogrula = _yukle("arsiv_dogrula", "araclar/arsiv-dogrula.py")
katalog = _yukle("katalog_guncelle", "sablonlar/bolum-acik-arsiv/araclar/katalog-guncelle.py")
pdf_md = _yukle("pdf_to_markdown", "sablonlar/bolum-acik-arsiv/araclar/pdf-to-markdown.py")


class TestSlugify(unittest.TestCase):
    def test_turkce_karakterler(self) -> None:
        self.assertEqual(olustur.slugify("İşletim Sistemleri I"), "isletim-sistemleri-i")
        self.assertEqual(olustur.slugify("Çıkmış Öğrenci Soruları!"), "cikmis-ogrenci-sorulari")
        self.assertEqual(pdf_md.slugify_stem("Hafta 03 — Döngüler & Koşullar"), "hafta-03-donguler-kosullar")


class TestArsivOlusturVeDogrula(unittest.TestCase):
    def test_yeni_arsiv_olusturma_ve_dogrulama(self) -> None:
        with tempfile.TemporaryDirectory() as gecici:
            hedef = Path(gecici) / "ornek-arsiv"
            olustur.arsiv_olustur(
                universite="Örnek Üniversitesi",
                bolum="Bilgisayar Mühendisliği",
                cikti=hedef,
                sinif_sayisi=2,
                dersler=[(1, "Algoritma ve Programlama"), (2, "Veri Yapıları")],
            )
            self.assertTrue((hedef / "LICENSE").is_file())
            self.assertTrue((hedef / "1-sinif" / "algoritma-ve-programlama" / "ders-notlari").is_dir())
            self.assertTrue((hedef / "2-sinif" / "veri-yapilari" / "cozumler").is_dir())

            readme = (hedef / "README.md").read_text(encoding="utf-8")
            self.assertIn("Örnek Üniversitesi", readme)
            self.assertIn("Bilgisayar Mühendisliği", readme)
            self.assertNotIn("[Üniversite Adı]", readme)

            hatalar = dogrula.arsiv_dogrula(hedef)
            self.assertEqual(hatalar, [])

    def test_mevcut_dizin_hatasi(self) -> None:
        with tempfile.TemporaryDirectory() as gecici:
            hedef = Path(gecici)
            with self.assertRaises(FileExistsError):
                olustur.arsiv_olustur("U", "B", hedef)

    def test_kirik_baglanti_ve_adlandirma_tespiti(self) -> None:
        with tempfile.TemporaryDirectory() as gecici:
            kok = Path(gecici)
            (kok / "README.md").write_text("[Kırık](yok.md)\n```md\n[Gormezden](gel.md)\n```\n", encoding="utf-8")
            (kok / "CONTRIBUTING.md").write_text("# Katkı\n", encoding="utf-8")
            (kok / "LICENSE").write_text("CC BY-SA 4.0\n", encoding="utf-8")
            sinav_dir = kok / "1-sinif" / "ders" / "cikmis-sorular"
            sinav_dir.mkdir(parents=True)
            (sinav_dir / "hatali_dosya.md").write_text("# test\n", encoding="utf-8")

            hatalar = dogrula.arsiv_dogrula(kok)
            self.assertEqual(len(hatalar), 2)
            self.assertTrue(any("Kırık bağlantı" in h for h in hatalar))
            self.assertTrue(any("Adlandırma uyuşmazlığı" in h for h in hatalar))


class TestKatalogVePdf(unittest.TestCase):
    def test_katalog_guncelle(self) -> None:
        with tempfile.TemporaryDirectory() as gecici:
            kok = Path(gecici)
            (kok / "README.md").write_text(
                "# Arşiv\n\n<!-- KATALOG:BASLA -->\neski\n<!-- KATALOG:BITIS -->\n",
                encoding="utf-8",
            )
            not_dir = kok / "1-sinif" / "matematik" / "ders-notlari"
            not_dir.mkdir(parents=True)
            (kok / "1-sinif" / "matematik" / "README.md").write_text("# Matematik I\n", encoding="utf-8")
            (not_dir / "hafta-01.md").write_text("# H1\n", encoding="utf-8")

            self.assertTrue(katalog.guncelle(kok))
            self.assertFalse(katalog.guncelle(kok, sadece_kontrol=True))
            guncel = (kok / "README.md").read_text(encoding="utf-8")
            self.assertIn("Matematik I", guncel)
            self.assertIn("| 1. Sınıf | [Matematik I](1-sinif/matematik/) | 1 | 0 | 0 |", guncel)

    def test_pdf_render_markdown(self) -> None:
        cikti = pdf_md.render_markdown(["Merhaba   \n\n\n\nDünya", "  ", "İkinci sayfa"], "not-01.pdf")
        self.assertIn("# Not 01", cikti)
        self.assertIn("## Sayfa 1", cikti)
        self.assertNotIn("## Sayfa 2", cikti)
        self.assertIn("## Sayfa 3", cikti)

        basliksiz = pdf_md.render_markdown(["A", "B"], "not.pdf", page_headers=False)
        self.assertNotIn("## Sayfa", basliksiz)


if __name__ == "__main__":
    unittest.main()
