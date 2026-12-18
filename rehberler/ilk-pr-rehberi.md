# İlk Açık Kaynak Katkısı (PR) Rehberi

> *"Açık kaynağa ilk adımı atmak için çekirdek derleyici yazmanız gerekmez; bir başkasına yarım saat kazandıracak tek bir belirsiz cümleyi düzeltmek bile gerçek bir mühendislik katkısıdır."*

Bu rehber, **tüketici** konumundan **üretici** konumuna geçmek isteyen öğrenciler ve yazılım geliştiriciler için sıfırdan ilk **Pull Request (PR)** sürecini adım adım anlatır.

---

## 1. Doğru Başlangıç Noktasını Seçmek

İlk katkıda yapılan en yaygın hata, 500.000 satırlık bir deponun en karmaşık mimari sorununa saldırmaktır. Bunun yerine **kullandığınız** bir aracı seçin ve şu mikro katkı türlerinden biriyle başlayın:

| Katkı Türü | Zorluk | Neden Etkilidir? |
| :--- | :---: | :--- |
| Dokümantasyon / kırık bağlantı / kurulum notu | Düşük | Yeni gelen her geliştiriciye doğrudan zaman kazandırır. |
| Tekrarlanabilir hata bildirimi (*Issue*) | Düşük | Bakımcıların en çok ihtiyaç duyduğu şey net yeniden üretim adımlarıdır. |
| `good first issue` / `help wanted` etiketli görevler | Orta | Bakımcılar tarafından yeni katkıcılar için bilinçli olarak ayrılmıştır. |
| Birim testi (*unit test*) ekleme | Orta | Kod tabanını bozma riski olmadan öğrenmenin en güvenli yoludur. |
| Türkçe çeviri veya örnek proje | Düşük–Orta | Yerel ekosistemin giriş bariyerini doğrudan düşürür. |

---

## 2. Adım Adım Git / GitHub İş Akışı

### Adım 1: Depoyu Çatallayın (*Fork*) ve Klonlayın
Hedef deponun GitHub sayfasında sağ üstteki **Fork** düğmesine tıklayın. Ardından kendi kopyanızı bilgisayarınıza indirin:

```bash
git clone https://github.com/KULLANICI-ADINIZ/PROJE-ADI.git
cd PROJE-ADI
git remote add upstream https://github.com/ANA-SAHIP/PROJE-ADI.git
```

### Adım 2: Yeni Bir Çalışma Dalı (*Branch*) Açın
Doğrudan `main` dalı üzerinde çalışmak yerine her değişiklik için açıklayıcı bir dal oluşturun:

```bash
git checkout -b duzelt/kurulum-belgesi
```

### Adım 3: Kodu Okuyun ve Küçük, Odaklı Değişiklik Yapın
- Önce deponun `CONTRIBUTING.md` ve `README.md` dosyalarını okuyun.
- Mevcut kod biçimine ve adlandırma kurallarına sadık kalın.
- Aynı PR içinde ilgisiz on farklı değişikliği karıştırmayın.

### Adım 4: Test Edin ve Temiz Commit Atın
```bash
git status
git diff
git add degisen-dosya.md
git commit -m "Düzelt: Kurulum adımındaki eksik Python sürüm notu"
```

### Adım 5: Gönderin ve Pull Request Açın
```bash
git push -u origin duzelt/kurulum-belgesi
```
GitHub'da açılan **Compare & pull request** düğmesine tıklayın. PR açıklamanızda şu üç soruyu kısa ve net yanıtlayın:
1. **Ne değişti?** (Kısa özet)
2. **Neden değişti?** (İlgili Issue varsa `Closes #123`)
3. **Nasıl doğrulandı?** (Çalıştırılan test veya komut)

---

## 3. Code Review (Kod İncelemesi) Adabı

Türkiye'de geliştiricilerin açık kaynaktan çekinmesinin en önemli nedenlerinden biri, doğrudan teknik eleştiriyi kişisel saldırı gibi algılamaktır. **Merton'ın Örgütlü Şüphecilik** ilkesini hatırlayın:

- **Eleştiri koda yöneliktir, size değil.** *"Bu döngü `O(n^2)` çalışıyor, `set` kullanabilir misin?"* cümlesi, kodunuzun daha iyi olması için ücretsiz mentorluktur.
- **Kısa ve yapıcı yanıtlar verin.** Öneriyi uyguladıysanız `Teşekkürler, güncelledim.` yeterlidir. Farklı düşünüyorsanız gerekçesini veriyle paylaşın.
- **Sabırlı olun.** Çoğu açık kaynak bakımcısı projeyi gönüllü yürütür; birkaç gün yanıt gelmemesi katkınızın değersiz olduğu anlamına gelmez.

---

## 4. Büyük Bir Kod Tabanını Okuma Taktikleri

1. **Testlerden başlayın:** İyi yazılmış bir test dosyası, o modülün ne yapmak istediğini en dürüst şekilde anlatır.
2. **Giriş noktasını bulun:** `main`, `cli`, `index` veya `app` dosyasından tek bir isteğin/komutun yolculuğunu izleyin.
3. **Son 10 PR'ı inceleyin:** Projenin canlı tasarım kararları ve inceleme beklentileri en net birleştirilmiş PR'larda görünür.
4. **Küçük bir soru sorun:** Tıkandığınızda denediğiniz adımları özetleyerek Issue veya Discussion açın.

---

## Hızlı Kontrol Listesi

- [ ] `CONTRIBUTING.md` okundu.
- [ ] `main` yerine yeni bir dalda çalışıldı.
- [ ] Değişiklik tek bir amaca odaklanıyor.
- [ ] Varsa mevcut testler ve doğrulama araçları çalıştırıldı.
- [ ] PR açıklaması açık, saygılı ve doğrulanabilir.

> Ana manifestoya dönmek için: [README.md](../README.md)
