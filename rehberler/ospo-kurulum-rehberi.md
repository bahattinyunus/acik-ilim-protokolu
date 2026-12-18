# Açık Kaynak Program Ofisi (OSPO) Kurulum Rehberi

> *"Kurumlarda açık kaynağa katkı vermemenin önündeki en büyük engel mühendislik eksikliği değil; hukuk, güvenlik ve yönetim süreçlerindeki belirsizliktir."*

**OSPO (Open Source Program Office)**; bir şirketin, üniversitenin veya kamu kurumunun açık kaynak yazılımları güvenli, hukuka uygun ve stratejik biçimde **tüketmesini**, **üretmesini** ve **sürdürmesini** düzenleyen merkezi yapıdır.

---

## 1. OSPO Neden Gereklidir?

| Sorun (OSPO Öncesi) | Çözüm (OSPO Sonrası) |
| :--- | :--- |
| Geliştirici tek satırlık `upstream PR` için aylarca onay bekler. | Önceden tanımlı lisans ve risk matrisiyle 48 saatte hızlı onay. |
| Kurum içi kapalı depolarda biriken "kirli yamalar" (*internal forks*). | **Upstream-First** politikasıyla yamaların ana projeye geri gönderilmesi. |
| Lisans uyumsuzluğu ve görünmeyen tedarik zinciri riskleri. | Otomatik **SBOM** (*Software Bill of Materials*) ve lisans taraması. |
| *"Kodumuz dışarı çıkarsa açıklarımız bulunur"* paranoyası. | Güvenlik açıklarını gizlemek yerine **Security Policy** ve denetimle kapatma. |
| Akademide kodun proje bitiminde rafa kalkması. | GitHub + **Zenodo DOI** ve **JOSS** ile yazılımın akademik çıktıya dönüşmesi. |

---

## 2. "Belirsizlik Yoluyla Güvenlik" Yanılgısını Aşmak

Güvenlik ve yönetim ekiplerinin en sık sorduğu dört soruya kurumsal yanıtlar:

1. **"Kodu açarsak rakiplerimiz kopyalar."**
   - *Yanıt:* Rekabet avantajınız loglama kütüphaneniz, arayüz bileşeniniz veya PDF dönüştürücünüz değildir; iş modeliniz, veriniz ve operasyonel hızınızdır. Ayrıştırıcı olmayan altyapıyı (*undifferentiated heavy lifting*) açmak bakım maliyetinizi düşürür.
2. **"Açık kaynak kodda zafiyet bulunur."**
   - *Yanıt:* Kapalı kodlar da zafiyet içerir; yalnızca onları saldırganlar bulur, savunucular göremez. Kodu açmadan önce gizli anahtar taraması (*secret scanning*), statik analiz ve `SECURITY.md` yayınlamak yeterlidir.
3. **"Hangi lisansı seçeceğimizi bilmiyoruz."**
   - *Yanıt:* Kurum için 3 varsayılan lisans belirleyin: kütüphaneler için **MIT** veya **Apache 2.0**, dokümantasyon/ders içeriği için **CC BY-SA 4.0**, copyleft gerektiren ortak altyapılar için **GNU GPLv3 / AGPLv3**.
4. **"Mühendislerin zamanı boşa gider."**
   - *Yanıt:* Yerel bir yamayı her sürüm güncellemesinde yeniden uyarlamak, o yamayı bir kez ana projeye göndermekten çok daha pahalıdır.

---

## 3. 90 Günlük Kurulum Yol Haritası

### 1–30. Gün: Envanter ve Temel Politika
- Kurumda kullanılan kritik açık kaynak bağımlılıklarının listesini (SBOM) çıkarın.
- Tek sayfalık **Katkı Politikası** yazın: Hangi katkılar (dokümantasyon, hata düzeltme, yeni depo) hangi onay katmanına tabidir?
- Hukuk, güvenlik ve mühendislikten birer temsilciyle hafif bir inceleme masası kurun.

### 31–60. Gün: Pilot Uygulama ve İlk Yayınlar
- 2–3 düşük riskli, yüksek faydalı dahili aracı veya üniversite ders materyalini açık kaynak olarak yayımlayın.
- Her depo için standart şablon uygulayın: `README.md`, `LICENSE`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`.
- Mühendislere/öğrencilere **Upstream-First** ve ilk PR atölyesi düzenleyin.

### 61–90. Gün: Otomasyon ve Teşvik Mekanizması
- CI/CD hattına lisans kontrolü ve gizli anahtar taraması ekleyin.
- **Şirketler için:** Performans değerlendirmesinde ve teknik kıdem kriterlerinde açık kaynak katkısına yer açın; kritik bağımlılıklara mikro sponsorluk başlatın.
- **Üniversiteler için:** Bölüm açık arşivlerini destekleyin; TÜBİTAK/BAP proje çıktılarında açık depo + Zenodo DOI kullanımını teşvik edin.

---

## 4. Ölçülebilir Başarı Göstergeleri (KPI)

- **Ortalama PR Onay Süresi:** Geliştiricinin talep açması ile onay alması arasındaki gün sayısı.
- **Upstream Oranı:** Açık kaynak kütüphanelere atılan yamaların yüzde kaçının ana projeye geri gönderildiği.
- **İç Çatal (*Internal Fork*) Sayısı:** Zamanla azalması beklenir.
- **Aktif Katkıcı Sayısı:** Dönem içinde en az bir açık kaynak katkısı sunan mühendis/öğrenci sayısı.
- **Yeniden Kullanım ve Atıf:** Yayımlanan depoların harici PR, indirme ve (akademide) DOI atıf sayısı.

> Ana manifestoya dönmek için: [README.md](../README.md)
