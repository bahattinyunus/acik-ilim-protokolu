# Değişiklik Günlüğü (Changelog)

Bu proje [Keep a Changelog](https://keepachangelog.com/tr/1.0.0/) ilkelerini ve [Anlamsal Sürümleme](https://semver.org/lang/tr/) düzenini izler.

## [2.0.0] — 2026-12-18

### Eklendi
- **Görsel Kimlik (`gorseller/`):** Kapak illüstrasyonu (`kapak-banner.jpg`), aynı renk paletine uyumlu 4 editoryal SVG diyagramı (`katedral-ve-pazar.svg`, `medeniyet-koprusu.svg`, `merton-cudos.svg`, `kampus-acik-arsiv.svg`) ve `README.md` içinde Mermaid diyagramı.
- **CLI Araçları (`araclar/`):**
  - `araclar/arsiv-olustur.py`: Şablondan yeni kampüs açık arşivi oluşturan, `LICENSE` kopyalayan ve ders kataloğunu dolduran sıfır bağımlılıklı CLI aracı.
  - `araclar/arsiv-dogrula.py`: Kırık göreli Markdown bağlantılarını, zorunlu yönetişim dosyalarını ve arşiv dosya adlandırma kurallarını denetleyen doğrulayıcı.
  - `sablonlar/bolum-acik-arsiv/araclar/katalog-guncelle.py`: Arşiv `README.md` içindeki ders kataloğu tablosunu otomatik güncelleyen betik.
  - `tests/test_araclar.py`: Tüm Python araçları için standart kütüphane (`unittest`) birim testleri.
- **Uygulama Rehberleri (`rehberler/`):**
  - `rehberler/ilk-pr-rehberi.md`
  - `rehberler/ospo-kurulum-rehberi.md`
  - `rehberler/kampus-arsiv-baslangic.md`
  - `rehberler/kavram-sozlugu.md`
- **Yönetişim, Otomasyon ve Atıf:**
  - `.github/workflows/dogrulama.yml` (GitHub Actions CI: `py_compile`, birim testleri, bağlantı/adlandırma doğrulama ve katalog güncellik kontrolü).
  - `.github/ISSUE_TEMPLATE/` (yeni analiz, kaynakça düzeltme, kampüs arşivi kaydı şablonları).
  - `CITATION.cff`, `BENIMSEYENLER.md` ve `CHANGELOG.md`.

### Güncellendi
- `sablonlar/bolum-acik-arsiv/araclar/pdf-to-markdown.py`: `--recursive`, `--slugify`, `--no-page-headers` ve `--dry-run` seçenekleri ile `requirements.txt` eklendi.
- `sablonlar/bolum-acik-arsiv/README.md`: Otomatik ders kataloğu işaretçileri ve güncel araç kullanım komutları eklendi.
- `README.md`: Hızlı başlangıç haritası, editoryal görseller, Mermaid diyagramları, atıf bölümü ve güncel rozetler eklendi.

## [1.0.0]

### Eklendi
- *Açık İlim Protokolü* ana manifestosu (`README.md`).
- Kampüs açık arşiv şablonu (`sablonlar/bolum-acik-arsiv/`) ve `pdf-to-markdown.py`.
- `LICENSE` (CC BY-SA 4.0), `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md` ve `.github/PULL_REQUEST_TEMPLATE.md`.
