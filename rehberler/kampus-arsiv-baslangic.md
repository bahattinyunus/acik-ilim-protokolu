# Kampüs Açık Arşivi Başlangıç Rehberi

> *"Bir bölümde geçmiş sınav özetleri ve ders notları kamuya açık bir GitHub deposuna taşındığı an, devrecilik ve bilgi tekeli tek hamlede işlevini yitirir."*

Bu rehber, kendi üniversite bölümünüz için **hukuken güvenli**, **sürdürülebilir** ve **yeni nesillere devredilebilir** bir açık ders ve sınav arşivi kurmanız için hazırlanmıştır.

---

## 1. İki Dakikada Arşiv İskeleti Oluşturma

Bu depodaki sıfır bağımlılıklı CLI aracını kullanarak bölümünüze özel şablonu tek komutla üretebilirsiniz:

```bash
python araclar/arsiv-olustur.py \
  --universite "Üniversitenizin Adı" \
  --bolum "Bölümünüzün Adı" \
  --sinif-sayisi 4 \
  --ders "1:Algoritma ve Programlama" \
  --ders "1:Matematik I" \
  --ders "2:Veri Yapıları" \
  --cikti ../bolum-acik-arsiv
```

Ardından oluşan klasörü yeni bir GitHub deposuna gönderin:

```bash
cd ../bolum-acik-arsiv
git init
git add .
git commit -m "Ekle: Bölüm açık arşivi başlatıldı"
```

> **İpucu:** Şablondaki örnek dersleri görmek isterseniz komuta `--ornekleri-koru` bayrağını ekleyebilirsiniz.

---

## 2. Hukuki ve Etik Güvenlik (Kırmızı Çizgiler)

Arşivin telif şikâyetiyle kapatılmaması ve herkes için güvenli kalması için şu ayrım esastır:

| Paylaşılabilir (Özgür ve Güvenli) | Paylaşılmamalı (Telif / Etik Riski) |
| :--- | :--- |
| Öğrencilerin kendi tuttuğu ders notları | Kapalı telifli ders kitaplarının PDF'leri |
| Sınav sonrası ortak hafızayla derlenen soru özetleri (*Gedächtnisprotokoll*) | İzinsiz fotoğraflanmış veya taranmış resmi sınav kâğıtları |
| Öğrencilerin kendi yazdığı özgün çözüm anlatımları | Öğretim üyesinin izinsiz alınan telifli slayt setleri |
| Açık lisanslı (CC BY / CC BY-SA / MIT) kaynaklar | Öğrenci kişisel verileri (ad, numara, not listesi — KVKK) |

---

## 3. *Gedächtnisprotokoll* (Hafıza Protokolü) Yöntemi

Alman teknik üniversitelerinde (TU Münih, RWTH Aachen, TU Berlin) öğrenci birliklerinin (*Fachschaft*) yıllardır kullandığı en temiz yöntem şudur:

1. Sınav çıkışında 3–5 öğrenci 15 dakika içinde hangi konulardan, hangi türde ve yaklaşık kaç puanlık soru geldiğini **kendi cümleleriyle** özetler.
2. Sorunun birebir telifli metni değil, **kavramsal yapısı ve ölçtüğü beceri** yazılır.
3. Dosya `cikmis-sorular/YYYY-<guz|bahar|yaz>-<vize|final|butunleme>.md` adıyla eklenir.
4. Çözümler ayrı bir dosyada (`cozumler/...-cozum.md`) topluluk tarafından PR ile geliştirilir.

---

## 4. Arşivi Canlı Tutma ve Devir Teslim Ritüeli

Kampüs projelerinin en büyük riski, kurucu ekip mezun olduğunda deponun sahipsiz kalmasıdır. Bunu önlemek için:

- **Her dönem başında:** 1. sınıflara 30 dakikalık *"GitHub ve Bölüm Arşivi"* tanışma oturumu yapın; ilk PR'larını kendi ders notlarıyla atmalarını teşvik edin.
- **En az 3 farklı sınıftan bakımcı (*maintainer*):** Yetki tek bir 4. sınıf öğrencisinde toplanmamalıdır.
- **Otomatik katalog ve doğrulama:** Yeni dosyalar eklendikçe `python araclar/katalog-guncelle.py` ile tablonuzu güncel tutun.
- **Resmi dizine kayıt:** Arşivinizi yayına aldıktan sonra bu depodaki [BENIMSEYENLER.md](../BENIMSEYENLER.md) dosyasına Pull Request açarak (veya ilgili Issue şablonunu kullanarak) ekleyin.

---

## 5. Araçlar Özeti

| Komut | Ne Yapar? |
| :--- | :--- |
| `python araclar/arsiv-olustur.py ...` | Yeni bölüm arşivi iskeleti oluşturur ve `LICENSE` kopyalar. |
| `python araclar/arsiv-dogrula.py --arsiv .` | Kırık Markdown bağlantılarını ve dosya adlandırma kurallarını denetler. |
| `python araclar/katalog-guncelle.py` | Arşiv `README.md` içindeki ders sayısı tablosunu otomatik günceller. |
| `python araclar/pdf-to-markdown.py not.pdf --slugify` | Kendi PDF notunuzu temiz Markdown taslağına çevirir. |

> Ana manifestoya dönmek için: [README.md](../README.md)
