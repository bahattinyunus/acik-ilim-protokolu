# Katkıda Bulunma Rehberi

Bu arşive ders notu, sınav sonrası derlenen soru özeti veya özgün çözüm ekleyerek sonraki dönem öğrencilerine doğrudan katkı sağlayabilirsiniz.

## Dosya Adlandırma Kuralları

- Küçük harf, ASCII karakter ve tire (`-`) kullanın (örn. `hafta-03-donguler.md`, `2025-bahar-final.md`).
- Ders notları: `<sinif>/<ders>/ders-notlari/hafta-XX-konu.md`
- Sınav özetleri: `<sinif>/<ders>/cikmis-sorular/YYYY-<guz|bahar|yaz>-<vize|final|butunleme>.md`
- Çözümler: `<sinif>/<ders>/cozumler/YYYY-<donem>-<sinav>-cozum.md`

## Adımlar

1. Depoyu **Fork** edin ve yeni bir dal açın (`git checkout -b ekle/algoritma-2025-final`).
2. Dosyanızı ilgili klasöre Markdown (`.md`) formatında ekleyin.
3. Gerekirse `araclar/pdf-to-markdown.py` betiğiyle kendi el/dijital not PDF'inizi taslak Markdown'a çevirin ve düzenleyin.
4. `git commit -m "Ekle: Algoritma 2025 bahar final özeti"` şeklinde kaydedip **Pull Request** açın.
