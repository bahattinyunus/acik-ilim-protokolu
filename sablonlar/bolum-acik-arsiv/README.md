# [Üniversite Adı] — [Bölüm Adı] Açık Ders ve Sınav Arşivi

> Bu depo, [Açık İlim Protokolü](https://github.com/bahattinyunus/acik-ilim-protokolu) kapsamında hazırlanmış standart **Kampüs Açık Arşiv Şablonu** kullanılarak oluşturulmuştur. Amaç; ders notlarını, ortak hafızayla derlenen sınav soru özetlerini ve özgün çözümleri kapalı gruplardan çıkarıp tüm öğrencilere eşit ve ücretsiz biçimde sunmaktır.

## Ders Kataloğu

<!-- KATALOG:BASLA -->
| Sınıf | Ders | Ders Notu | Sınav Özeti | Çözüm |
| :--- | :--- | :---: | :---: | :---: |
| 1. Sınıf | [Algoritma ve Programlama](1-sinif/algoritma-ve-programlama/) | 1 | 1 | 1 |
| 2. Sınıf | [İşletim Sistemleri](2-sinif/isletim-sistemleri/) | 0 | 0 | 0 |
| 2. Sınıf | [Veri Yapıları](2-sinif/veri-yapilari/) | 0 | 0 | 0 |
| **Toplam** | **3 ders** | **1** | **1** | **1** |
<!-- KATALOG:BITIS -->

> Yeni dosya ekledikten sonra tabloyu güncellemek için: `python araclar/katalog-guncelle.py`

## Kullanım

Bu klasörü ana depodaki `python araclar/arsiv-olustur.py` komutuyla otomatik oluşturabilir veya doğrudan kopyalayabilirsiniz:

1. Bu dosyadaki `[Üniversite Adı]` ve `[Bölüm Adı]` alanlarını güncelleyin.
2. Kök dizindeki `LICENSE` dosyasını (CC BY-SA 4.0) bu deponun köküne kopyalayın.
3. Sınıf ve ders klasörlerini kendi bölüm müfredatınıza göre düzenleyin.
4. Katalog tablosunu güncellemek için `python araclar/katalog-guncelle.py` çalıştırın.

## Dizin Yapısı

```text
bolum-acik-arsiv/
├── README.md
├── CONTRIBUTING.md
├── .github/
│   └── PULL_REQUEST_TEMPLATE.md
├── 1-sinif/
│   └── algoritma-ve-programlama/
│       ├── ders-notlari/
│       ├── cikmis-sorular/
│       └── cozumler/
├── 2-sinif/
│   ├── veri-yapilari/
│   └── isletim-sistemleri/
├── 3-sinif/
├── 4-sinif/
└── araclar/
    ├── katalog-guncelle.py
    ├── pdf-to-markdown.py
    └── requirements.txt
```

## Hukuki ve Etik İlkeler

- Arşive **telif hakkı ihtilafı doğurabilecek kapalı kurum dokümanları, ders kitabı PDF'leri veya izinsiz sınav kâğıdı taramaları** yüklenmez.
- Yalnızca öğrencilerin kendi tuttukları ders notları, sınav sonrası ortak hafızayla derlenen soru özetleri (*Gedächtnisprotokoll*) ve öğrencilerin kendi yazdığı özgün çözüm anlatımları eklenir.
- Katkı göndermeden önce [CONTRIBUTING.md](CONTRIBUTING.md) dosyasını okuyun.
