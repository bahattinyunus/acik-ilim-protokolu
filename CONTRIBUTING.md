# Katkıda Bulunma Rehberi

**Açık İlim Protokolü**, eleştirdiği kapalı bilgi kültürünün aksine herkesin katkısına açık, yaşayan bir doküman ve araç setidir. Katkılarınız; bir yazım hatası düzeltmesinden yeni bir ülke akademisi incelemesine, sosyolojik bir gözlemden kampüs arşiv şablonu iyileştirmesine kadar her ölçekte değerlidir.

## Katkı Türleri

- **İçerik ve Analiz:** Yeni tarihsel vakalar, sosyolojik analizler, ülke modelleri, kurumsal dönüşüm örnekleri veya teolojik/felsefi perspektifler.
- **Kaynakça ve Doğrulama:** Mevcut iddiaları güçlendiren birincil kaynaklar, kitap/makale atıfları veya veri güncellemeleri.
- **Şablon ve Araçlar:** `araclar/` ve `sablonlar/bolum-acik-arsiv/` altındaki CLI betikleri, ders/sınav arşivi şablonları veya PDF/Markdown dönüştürme araçları.
- **Rehberler ve Sözlük:** `rehberler/` altındaki uygulama kılavuzları (ilk PR, OSPO, kampüs arşivi, kavram sözlüğü).
- **Dil ve Biçim:** Türkçe imla, anlatım açıklığı, Markdown bağlantıları ve erişilebilirlik iyileştirmeleri.

> İlk kez açık kaynak katkısı yapıyorsanız adım adım anlatım için [İlk PR Rehberi](rehberler/ilk-pr-rehberi.md) dosyasına göz atabilirsiniz.

## Katkı Akışı

1. Depoyu **Fork** edin ve yerel bilgisayarınıza klonlayın:
   ```bash
   git clone https://github.com/bahattinyunus/acik-ilim-protokolu.git
   cd acik-ilim-protokolu
   ```
2. Yeni ve açıklayıcı bir dal (*branch*) oluşturun:
   ```bash
   git checkout -b katki/kisa-aciklama
   ```
3. Değişikliklerinizi yapın ve kısa, açık bir commit mesajı kullanın:
   - `Ekle:` Yeni bölüm, vaka analizi, kaynakça veya araç (örn. `Ekle: Osmanlı vakıf kütüphaneleri analizi`)
   - `Düzelt:` İmla, bağlantı, olgusal hata veya kod hatası
   - `Güncelle:` Mevcut içeriğin genişletilmesi veya netleştirilmesi
4. Pull Request açmadan önce doğrulama ve testleri çalıştırın:
   ```bash
   python -m unittest discover -s tests -v
   python araclar/arsiv-dogrula.py --repo
   ```
5. Dalınızı kendi fork'unuza gönderin (`git push origin katki/kisa-aciklama`) ve bir **Pull Request** açın.

## İçerik ve Kaynak İlkeleri

- **Fikre Odaklanma:** Eleştiriler kişilere değil; yapılara, teşvik mekanizmalarına ve kurumlara yönelmelidir.
- **Doğrulanabilirlik:** Tarihsel olaylar, istatistikler, kurumsal uygulamalar ve alıntılar için mümkün olduğunda yazar, eser veya bağlantı belirtin.
- **Telif Hakkı:** Yalnızca özgün katkıları veya uygun açık lisanslı materyalleri ekleyin. Kapalı telifli ders kitapları veya izinsiz sınav kâğıdı taramaları paylaşmayın.
- **Lisans:** Bu depoya gönderilen tüm katkılar [LICENSE](LICENSE) dosyasında belirtilen **CC BY-SA 4.0** lisansı altında paylaşılır.
