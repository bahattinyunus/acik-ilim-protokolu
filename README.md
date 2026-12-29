![Açık İlim Protokolü: Kapalı Devre Kültüründen Kamusal Akıl Mimarisine](gorseller/kapak-banner.jpg)

# Açık İlim Protokolü: Kapalı Devre Kültüründen Kamusal Akıl Mimarisine

> *“İnsan bu dünyaya ilim ve dua vasıtasıyla tekemmül etmek için gelmiştir.”*  
> — **Bediüzzaman Said Nursî**

[![Lisans: CC BY-SA 4.0](https://img.shields.io/badge/Lisans-CC%20BY--SA%204.0-lightgrey.svg)](LICENSE)
[![Doğrulama](https://github.com/bahattinyunus/acik-ilim-protokolu/actions/workflows/dogrulama.yml/badge.svg)](https://github.com/bahattinyunus/acik-ilim-protokolu/actions/workflows/dogrulama.yml)
[![Durum: Yaşayan Protokol](https://img.shields.io/badge/Durum-Ya%C5%9Fayan%20Protokol-2ea44f.svg)](CHANGELOG.md)
[![Disiplinler: Epistemoloji • Tarih • Sosyoloji • Mühendislik](https://img.shields.io/badge/Kapsam-Disiplinleraras%C4%B1%20Analiz-1f6feb.svg)](#)
[![Katkıya Açık](https://img.shields.io/badge/Pull%20Request-A%C3%A7%C4%B1k-orange.svg)](#13-katk%C4%B1da-bulunma-ve-protokol-y%C3%B6neti%C5%9Fimi)

> *"Bilgi, paylaşıldıkça eksilen fiziksel bir meta değil; dağıtıldıkça bileşik faizle büyüyen kamusal bir altyapıdır. Bilgiyi saklayarak kurulan her otorite, zamanla kendi cehaletinin bekçiliğine dönüşür."*

> *"Yeterince çok göz baktığında, tüm hatalar sığlaşır (Linus Yasası)."* — **Eric S. Raymond**, *The Cathedral and the Bazaar*

> *"Bilimsel bilginin bulguları toplumsal işbirliğinin ürünüdür ve topluluğa aittir; bilginin mülkiyet hakkı, yalnızca o bilgiyi kamuya ilk kez açanın entelektüel tanınırlığıyla sınırlıdır."* — **Robert K. Merton**, *The Sociology of Science*

---

## Protokol Özeti ve Temel Tez

**Açık İlim Protokolü**; Türkiye yazılım, mühendislik ve akademi ekosisteminin neden **küresel açık kaynak (open-source) dünyasının çok iştahlı bir tüketicisi, ancak zayıf bir üreticisi** konumunda kaldığını; bu tablonun bireysel veya genetik bir kusur değil, **yüzyıllara yayılan tarihsel, teolojik, kurumsal ve pedagojik teşvik mekanizmalarının** doğal bir çıktısı olduğunu inceleyen kapsamlı bir sosyo-teknik manifestodur.

Protokol, iki temel zihniyet ve kurumsal mimari arasındaki gerilimi merkeze alır:

1. **Epistemik Kıtlık (Kapalı Devre İşletim Sistemi):** Bilgiyi bir defa üretilip tüketilen, başkasına verildiğinde sahibinin elinden eksilen ve yalnızca *sadakat, biat veya grup aidiyeti* karşılığında dağıtılan bir **iktidar aracı** olarak görme refleksi.
2. **Epistemik Bolluk (Açık Kaynak İşletim Sistemi):** Bilgiyi paylaşıldıkça hata ayıklanan, standartlaşan, ölçeklenen ve üretenine küresel itibar, teknik otorite ve bileşik getiri sağlayan **ortak bir kamusal sermaye** olarak konumlandırma kültürü.

Bu çalışma; günümüzdeki bir teknoloji şirketinin kullandığı açık kaynak kütüphaneye yama (`upstream PR`) göndermekten kaçınmasıyla, üniversite amfisinde üst sınıfların çıkmış sınav sorularını *"devrecilik"* tekelinde tutması, Orta Çağ loncalarının *"meslek sırrı"* korumacılığı ve kadim ilim geleneklerindeki *"ketm-i ilm"* (bilgiyi gizleme) yasağının tarihsel ihlalleri arasında doğrudan bir yapısal süreklilik bulunduğunu savunur.

### Depo Haritası ve Hızlı Başlangıç

| Bileşen | Yol / Bağlantı | Amaç |
| :--- | :--- | :--- |
| **İlk PR Rehberi** | [`rehberler/ilk-pr-rehberi.md`](rehberler/ilk-pr-rehberi.md) | Öğrenci ve geliştiriciler için sıfırdan ilk açık kaynak katkısı |
| **OSPO Kurulum Rehberi** | [`rehberler/ospo-kurulum-rehberi.md`](rehberler/ospo-kurulum-rehberi.md) | Şirket ve üniversiteler için 90 günlük açık kaynak ofisi planı |
| **Kampüs Arşiv Rehberi** | [`rehberler/kampus-arsiv-baslangic.md`](rehberler/kampus-arsiv-baslangic.md) | Telifsiz ve sürdürülebilir bölüm arşivi kurma kılavuzu |
| **Kavram Sözlüğü** | [`rehberler/kavram-sozlugu.md`](rehberler/kavram-sozlugu.md) | Manifestodaki disiplinlerarası terimlerin kısa sözlüğü |
| **Arşiv Oluşturucu CLI** | [`araclar/arsiv-olustur.py`](araclar/arsiv-olustur.py) | Tek komutla bölümünüze özel açık arşiv deposu üretir |
| **Doğrulama Aracı** | [`araclar/arsiv-dogrula.py`](araclar/arsiv-dogrula.py) | Kırık Markdown bağlantıları ve adlandırma kurallarını denetler |
| **Hazır Kampüs Şablonu** | [`sablonlar/bolum-acik-arsiv/`](sablonlar/bolum-acik-arsiv/) | Kopyalanıp hemen kullanılabilecek standart arşiv yapısı |
| **Benimseyenler Dizini** | [`BENIMSEYENLER.md`](BENIMSEYENLER.md) | Protokolü uygulayan bölüm ve toplulukların ortak listesi |

---

## İçindekiler

1. [Dijital Ortak Malların Trajedisi ve Türkiye Ekosisteminin Röntgeni](#1-dijital-ortak-mallar%C4%B1n-trajedisi-ve-t%C3%BCrkiye-ekosisteminin-r%C3%B6ntgeni)
2. [Medeniyetler Tarihinde Bilgi Tekeli ve Açık Bilim Devrimleri](#2-medeniyetler-tarihinde-bilgi-tekeli-ve-a%C3%A7%C4%B1k-bilim-devrimleri)
3. [İnanç Sistemleri, Teoloji ve İnsan Pratiği Arasındaki Büyük Çelişki](#3-i%CC%87nan%C3%A7-sistemleri-teoloji-ve-i%CC%87nsan-prati%C4%9Fi-aras%C4%B1ndaki-b%C3%BCy%C3%BCk-%C3%A7eli%C5%9Fki)
4. [Kapalı Kutu Mühendisliği: Üniversite Eğitimindeki Yapısal Kökler](#4-kapal%C4%B1-kutu-m%C3%BChendisli%C4%9Fi-%C3%BCniversite-e%C4%9Fitimindeki-yap%C4%B1sal-k%C3%B6kler)
5. [Devrecilik ve Çıkmış Soru Ekonomisinin Sosyolojik Anatomisi](#5-devrecilik-ve-%C3%A7%C4%B1km%C4%B1%C5%9F-soru-ekonomisinin-sosyolojik-anatomisi)
6. [Küresel Akademi Modelleri: Açık Kaynakta Lider Ülkelerin Dizgesi](#6-k%C3%BCresel-akademi-modelleri-a%C3%A7%C4%B1k-kaynakta-lider-%C3%BClkelerin-dizgesi)
7. [Bilim Felsefesi ve Epistemoloji Perspektifinden Açık Kaynak](#7-bilim-felsefesi-ve-epistemoloji-perspektifinden-a%C3%A7%C4%B1k-kaynak)
8. [Sosyolojik Kök Neden Analizi: Neden Kırıldık ve Nasıl Düzeliriz?](#8-sosyolojik-k%C3%B6k-neden-analizi-neden-k%C4%B1r%C4%B1ld%C4%B1k-ve-nas%C4%B1l-d%C3%BCzeliriz)
9. [Katedralden Pazara: Çok Katmanlı Dönüşüm Protokolü](#9-katedralden-pazara-%C3%A7ok-katmanl%C4%B1-d%C3%B6n%C3%BC%C5%9F%C3%BCm-protokol%C3%BC)
10. [Kampüsler İçin Açık Ders ve Sınav Arşivi Mimarisi](#10-kamp%C3%BCsler-i%C3%A7in-a%C3%A7%C4%B1k-ders-ve-s%C4%B1nav-ar%C5%9Fivi-mimarisi)
11. [Açık Kaynak ve Açık Bilgi Lisanslama Matrisi](#11-a%C3%A7%C4%B1k-kaynak-ve-a%C3%A7%C4%B1k-bilgi-lisanslama-matrisi)
12. [Disiplinlerarası Okuma ve Referans Bibliyografyası](#12-disiplinleraras%C4%B1-okuma-ve-referans-bibliyografyas%C4%B1)
13. [Katkıda Bulunma ve Protokol Yönetişimi](#13-katk%C4%B1da-bulunma-ve-protokol-y%C3%B6neti%C5%9Fimi)
14. [Kaynak Gösterme (Atıf)](#14-kaynak-g%C3%B6sterme-at%C4%B1f)

---

## 1. Dijital Ortak Malların Trajedisi ve Türkiye Ekosisteminin Röntgeni

> *"Ortak kullanılan bir mülke herkes sahip çıkar ama kimse onun bakımını üstlenmez; çünkü her birey kendi kısa vadeli çıkarını ortak yararın önüne koyar."* — **Aristoteles**, *Politika*

İktisat ve siyaset bilimi literatüründe **Bedavacı Problemi (Free-Rider Problem)** ve **Ortak Malların Trajedisi (Tragedy of the Commons)** olarak tanımlanan olgu, modern yazılım dünyasında en belirgin biçimde açık kaynak ekosisteminde gözlemlenir.

Küresel GitHub ekosistem raporlarına bakıldığında Türkiye, geliştirici hesabı sayısı ve yıllık büyüme hızı açısından Avrupa ve Orta Doğu bölgesinde genellikle üst sıralarda yer alır. Ancak ölçütler **çekirdek projelere kod gönderme (Pull Request), hata ayıklama (Issue/Patch), kütüphane bakımı (Maintainership) ve açık standart geliştirme** eksenine kaydırıldığında tablo tersine döner.

### 1.1. Küresel Ekosistem Karşılaştırması

*Not: Tablodaki sınıflandırmalar bölgesel ekosistemlerin genel eğilimlerini ve baskın kurumsal dinamiklerini yansıtmaktadır.*

| Bölge / Ülke Grubu | Tüketim / Üretim Dengesi | Baskın Ekosistem Dinamiği ve Teşvik Mekanizması |
| :--- | :--- | :--- |
| **ABD ve Batı Avrupa** *(Almanya, İngiltere, Hollanda)* | Yüksek tüketim / Çok yüksek üretim | Google, Meta, Microsoft, SAP ve Red Hat gibi teknoloji devleri açık kaynağa doğrudan tam zamanlı mühendis, altyapı ve vakıf fonu ayırır. Standardı belirlemek ticari üstünlük demektir. |
| **Çin ve Hindistan** | Çok yüksek hacimli katkı | Çin'de Alibaba, Tencent ve DeepSeek gibi aktörler Batı tekellerini kırmak için stratejik açık kaynak üretir. Hindistan'da ise genç geliştiriciler küresel iş pazarına (GSoC vb.) girmek için yoğun katkı sunar. |
| **Doğu Avrupa ve Brezilya** *(Polonya, Ukrayna, Rusya)* | Dengeli / Niş altyapılarda güçlü | Geliştirici başına düşen çekirdek proje katkısı, veritabanı/derleyici mühendisliği ve kütüphane sahipliği genellikle Türkiye ortalamasının üzerindedir. |
| **Türkiye** | Çok yüksek tüketim / Düşük üretim | Lisans maliyetinden kaçınmak için yoğun kullanım vardır; ancak ana projelere (`upstream`) kod gönderme kültürü ve kurumsal sponsorluk sınırlıdır. |

### 1.2. Oyun Teorisi Perspektifi: Açık Kaynakta "Bedavacı" Matrisi

Kurumların ve bireylerin açık kaynağa katkı vermeme refleksi, klasik **Kamu Malları Oyunu (Public Goods Game)** üzerinden modellenebilir. Bir açık kaynak kütüphaneyi kullanan iki aktör (Kurum A ve Kurum B) varsayıldığında ortaya çıkan stratejik tuzak şöyledir:

| | **Kurum B: Katkı Sunar (`Upstream PR`)** | **Kurum B: Sadece Tüketir (`Free-Ride`)** |
| :--- | :--- | :--- |
| **Kurum A: Katkı Sunar (`Upstream PR`)** | **İdeal Denge (Bolluk):** Kütüphane hızla olgunlaşır, bakım maliyeti bölüşülür, her iki kurum da yüksek kaliteli altyapıya sahip olur. | **Enayi Tuzağı Algısı:** Kurum A mühendislik eforu harcar; Kurum B hiçbir maliyet ödemeden aynı iyileştirmeyi bedavaya kullanır. |
| **Kurum A: Sadece Tüketir (`Free-Ride`)** | **Asimetrik Kazanç:** Kurum A kısa vadede zaman ve bütçe tasarrufu sağlar; Kurum B sistemi ayakta tutar. | **Ortak Malların Trajedisi (Durgunluk):** Kimse kod göndermez; projede güvenlik açıkları birikir, kurumlar içeride kirli yamalarla boğuşur. |

Kurumsal güvenin düşük olduğu ekosistemlerde aktörler, *"ben emek verirsem rakibim bedavaya faydalanır"* korkusuyla çoğunlukla **sağ alt kareye (karşılıksız tüketim ve kapalı yama)** sıkışır.

### 1.3. Türkiye'deki Tıkanıklığı Besleyen Yapısal Faktörler

* **Kurumsal Paranoya ve "Bedava Yazılım" Zihniyeti:** Bankalar, telekom şirketleri ve büyük teknoloji tüketicileri açık kaynağı bir **üretim ve işbirliği felsefesi** olarak değil, *"lisans bedeli ödenmeyen ucuz maliyet kalemi"* olarak görür. İçeride geliştirilen genel amaçlı bir aracın GitHub'da paylaşılması istendiğinde:
  * *Hukuk departmanı* lisans ve telif sorumluluğundan çekinir.
  * *Siber güvenlik birimi* *"kodumuz dışarı çıkarsa açıklarımız bulunur"* paranoyasıyla veto koyar (bu yaklaşım güvenlik literatüründe **Security through Obscurity** — *belirsizlik yoluyla güvenlik* yanılgısı olarak bilinir ve modern mühendislikte zayıf bir savunma kabul edilir).
  * *Üst yönetim* ise *"rakibimiz bizim emeğimizi bedavaya kullanacak"* refleksiyle projeyi kilitler.
* **Upstream Yerine "Kirli Yama (Workaround)" Kültürü:** Kullanılan açık kaynak bir araçta hata tespit edildiğinde, depoyu çatallayıp (`fork`) çözümü ana projeye (`upstream`) geri göndermek yerine, kurum içi kapalı depoda geçici bir yama atılıp geçilir. Ana proje güncellendiğinde kurum kendi yamalarıyla uyumsuzluk yaşar ve teknik borç büyür.
* **"Yangın Söndürme" Odaklı İş Modeli:** Sektörün uzun yıllar ürün geliştirmekten ziyade ajans, taşeron (outsource) ve hızlı teslimat ekseninde büyümesi, mühendise modüler ve dokümante edilmiş açık araçlar tasarlama vakti tanımaz.
* **Ekonomik Gerçeklik ve Kariyer Getirisi (ROI) Asimetrisi:** Geçim baskısı ve enflasyon koşullarında geliştiriciler mesai sonrası küresel topluluklara ücretsiz kod yazmak yerine ek gelir getiren freelance işlere yönelir. Yerel işe alım süreçlerinde GitHub profilinin ağırlığı da küresel pazara kıyasla daha düşüktür.
* **Beyin Göçü ve İletişim Bariyeri:** Küresel açık kaynak topluluklarında aktif olan pek çok nitelikli mühendisin yurt dışına taşınması ülke istatistiklerini doğrudan etkilerken; teknik İngilizce ve doğrudan eleştiriye dayalı *Code Review* kültürü yerel geliştiricilerde çekince yaratır.

---

## 2. Medeniyetler Tarihinde Bilgi Tekeli ve Açık Bilim Devrimleri

![Medeniyetler Tarihinde Bilgi Köprüsü](gorseller/medeniyet-koprusu.svg)
*Beytülhikme'den matbaaya, Doğu Asya'dan modern açık bilim ve algoritma ekosistemlerine uzanan kesintisiz bilgi akışı.*

Açık kaynak kültürü 2000'lerde GitHub ile başlamadı; insanlık tarihindeki **"bilgiyi kamulaştırma" (açık bilim)** ile **"bilgiyi tekelleştirme" (lonca sırrı)** arasındaki yüzlerce yıllık mücadelenin dijital çağa taşınmış halidir. Her toplumun bugün teknoloji üretiminde durduğu yer, matbaaya, mülkiyet hukukuna, devlete ve usta-çırak ilişkisine tarihsel olarak nasıl yaklaştığının bir sonucudur.

### 2.1. Dört Ana Medeniyet Havzasının Tarihsel Karşılaştırması

| Medeniyet Havzası | Tarihsel Başlangıç Kodu | Kırılma Anı ve Nedeni | Bugün Geldiği Nokta |
| :--- | :--- | :--- | :--- |
| **Batı Avrupa ve Anglo-Sakson Dünyası** | Orta Çağ zanaat lonca sırları ve kilise metin tekeli | Matbaa patlaması, 1660 *Royal Society* açık bilim devrimi ve erken yayın hukuku | Açık kaynağın kurumsal mimarı; bilgiyi paylaşana statü, öncelik hakkı ve sermaye veren ekosistem |
| **Osmanlı ve Türkiye Çizgisi** | Ahilik/gedik *"meslek sırrı"* ve sözlü icazet geleneği | Matbaanın sivil hayata geç girmesi ve devlet merkezli (tepeden inme) modernleşme | Teknoloji adaptasyonu ve tüketimi çok yüksek; ancak kapalı devre ve *"devreci"* üretim kültürü |
| **Çin ve Doğu Asya** | İmparatorluk Mandarin bürokrasisi ve dışa kapanma | Batı teknoloji ambargolarını kırma ve ulusal sanayi bağımsızlığı stratejisi | Pragmatik dev; kendi standartlarını kurmak için devasa hacimde açık kaynak ve *open-weights* AI üretimi |
| **Rusya ve Doğu Avrupa** | Kapalı Sovyet askeri-akademik enstitüleri ve donanım kıtlığı | 1991 sonrası küresel pazara entegrasyon ve derin matematik mirası | Teorik derinliği yüksek; altyapı, veritabanı ve algoritma odaklı güçlü açık kaynak katkıcıları |

### 2.2. Batı Avrupa ve Anglo-Sakson Havzası: "Lonca Sırrı"ndan "Açık Bilim"e

* **Tarihsel Başlangıç:** Orta Çağ Avrupası'nda zanaat loncaları (*guilds*) üretim tekniklerini sıkı biçimde gizlerdi. Örneğin Venedik Cumhuriyeti'nde Murano adasındaki cam ustalarının üretim sırlarını dışarı çıkarması ağır biçimde cezalandırılırdı. Bilgi, kapalı kapılar ardında babadan oğula veya sadık çırağa geçerdi.
* **Kırılma Noktası:** 15. yüzyılda matbaanın Avrupa'ya yayılması ve 17. yüzyıldaki Bilim Devrimi bu tekelci duvarı sarstı. Özellikle 1660 yılında Londra'da kurulan **Royal Society (Kraliyet Cemiyeti)** ve yayın organı *Philosophical Transactions*, simyacıların gizlilik geleneğini reddederek şu kuralı kurumsallaştırdı: *"Bulduğun yöntemi ve deneyi herkesin tekrarlayabileceği şeffaflıkta yayımla; biz de o buluşun ilk sahibinin sen olduğunu (öncelik hakkı) tescilleyelim ve seni ödüllendirelim."*
* **Bugünkü Sonuç:** "Bilgiyi açarsam kaybederim" korkusunun yerini **"bilgiyi açıp standardı ben belirlersem kazanırım"** rasyonelliği aldı. Linux çekirdeğinden Python'a, Kubernetes'ten React'e kadar küresel dijital altyapının ana gövdesini bu kurumsal güven mirası ayakta tutmaktadır.

### 2.3. Osmanlı'dan Cumhuriyet'e Türkiye Çizgisi: "Gedik Sırrı" ve Devlet Merkezli Modernleşme

* **Tarihsel Başlangıç:** Osmanlı esnaf ve zanaat teşkilatı olan Ahilik ve sonrasında gelen **gedik/lonca** düzeninde mesleki bilgi kutsal bir *"meslek sırrı"* olarak kodlanmıştı. Usta, sanatının inceliklerini herkese açmaz; yalnızca kendisine yıllarca hizmet, sadakat ve itaat göstermiş çırağına törenle "el vererek" (**icazet**) aktarırdı. Matbaanın sivil, ticari ve bilimsel hayata geç entegre olması, bilginin yazılı, standart ve kamusal bir ağa dönüşmesini geciktirdi; bilgi **sözlü, yerel ve hiyerarşik** kaldı.
* **Kırılma Noktası:** 18. ve 19. yüzyıllarda Batı karşısındaki askeri ve teknik geriliği kapatmak için başlatılan modernleşme hamleleri (Mühendishane-i Bahr-i Hümâyun, Mühendishane-i Berr-i Hümâyun, Tıbbiye), sivil toplumun kendi içinden değil, **devletin tepeden inme kurumları** eliyle yürütüldü. Bu durum toplum zihninde bilginin ve teknolojinin *"devlet tarafından üretilen veya dışarıdan hazır getirilip uygulanan"* bir olgu olduğu algısını yerleştirdi.
* **Bugünkü Sonuç:** Tarihsel olarak bilgiyi *"sadık olana verilen bir sır"* olarak kodlayan bu kolektif hafıza, bugün üniversite amfilerinde *"üst sınıfla iyi geçin, çıkmış soruyu kap"* devreciliğine; şirketlerde ise *"kodu dışarı açarsak rakibimiz kopyalar"* paranoyasına dönüşmüştür. Teknolojiyi hızlı tüketme ve uyarlama becerimiz çok yüksekken, ortak havuza karşılıksız kaynak bırakma refleksimiz hâlâ zayıftır.

### 2.4. Çin ve Doğu Asya: "Mandarin Tekeli"nden "Stratejik Açık Kaynağa"

* **Tarihsel Başlangıç:** Çin; kâğıdı, matbaayı, pusulayı ve barutu Batı'dan yüzyıllar önce icat etmesine rağmen bilgiyi imparatorluk bürokrasisinin (**Mandarin sınıfı**) tekelinde tuttu. 15. yüzyıldan itibaren dış dünyaya kapanma kararı alındığında, sivil rekabet ve açık paylaşım mekanizmaları bulunmadığı için bu icatlar sanayi devrimine dönüşemeyip durağanlaştı. Japonya ise 19. yüzyıla kadar süren izolasyonun ardından Meiji Restorasyonu ile devlet destekli tersine mühendislik ve endüstriyel öğrenme seferberliği başlattı.
* **Kırılma Noktası:** 20. yüzyılın sonunda Çin, küresel yazılım ve donanım altyapısının büyük ölçüde ABD merkezli kapalı lisansların (Windows, Oracle, Cisco vb.) kontrolünde olduğunu gördü. Ticari yaptırımlara ve teknoloji ambargolarına karşı en etkili stratejik aracın **açık kaynak** olduğunu fark etti.
* **Bugünkü Sonuç:** Çin'in günümüzdeki açık kaynak atılımı romantik bir paylaşım kültüründen ziyade **jeopolitik ve ticari bir stratejiden** beslenir. Alibaba, Tencent, Huawei ve DeepSeek gibi aktörler, Batı'nın kapalı lisans duvarlarını aşmak ve küresel standardı kendi ekosistemlerine çekmek için dünyaya büyük ölçekte açık kaynak yazılım ve açık ağırlıklı (*open-weights*) yapay zeka modelleri sunmaktadır.

### 2.5. Rusya ve Doğu Avrupa: "Donanım Kıtlığı"ndan "Algoritma İhracına"

* **Tarihsel Başlangıç:** Sovyetler Birliği ve Doğu Bloku ülkelerinde bilgi devlet tekeli altındaydı ve Batılı anlamda sivil bir açık kaynak topluluğu yoktu. Ancak burada kritik bir mühendislik yan etkisi doğdu: Batı'daki kadar güçlü mikroişlemcilere ve donanım bolluğuna erişemeyen mühendisler, ellerindeki kısıtlı donanımlardan maksimum verim alabilmek için **çok derin bir matematik, fizik ve algoritma disiplini** geliştirdiler.
* **Kırılma Noktası:** 1991'de Doğu Bloku dağıldığında, elinde güçlü bir teorik birikim olan ancak yerel sermaye ve donanım altyapısı bulunmayan milyonlarca mühendis küresel internete bağlandı.
* **Bugünkü Sonuç:** Yerel pazarda sermaye bulamayan bu mühendisler, yeteneklerini dünyaya kanıtlamak için açık kaynağa sarıldı. Bugün dünya internet trafiğinin önemli bir bölümünü taşıyan **Nginx**, modern Android geliştirmenin dili **Kotlin** ve yüksek performanslı analitik veritabanı **ClickHouse** gibi projelerin bu coğrafyadan çıkmasının temel nedeni, kıtlıktan doğan mühendislik derinliğinin açık kaynak vitrinine taşınmasıdır.

---

## 3. İnanç Sistemleri, Teoloji ve İnsan Pratiği Arasındaki Büyük Çelişki

Kadim dinlerin kutsal metinleri ile insanların tarihsel ve toplumsal pratikleri arasında bu konuda **belirgin bir tezat** bulunur. Neredeyse bütün büyük inanç gelenekleri bilgiyi saklamayı ve tekelleştirmeyi ağır bir ahlaki zaaf sayarken; insanlar tarih boyunca aynı dinlerin kurumlarını kullanarak bilgiyi **ruhban sınıfının, zümrelerin veya cemaatlerin tekeline** hapsetmiştir.

### 3.1. Teolojik İdeal ve Toplumsal Pratik Karşılaştırma Matrisi

| İnanç / Gelenek | Teolojik İlke *(Din Ne Diyor?)* | Toplumsal Pratik *(İnsanlar Ne Yapıyor?)* |
| :--- | :--- | :--- |
| **İslam** | İlim saklanamaz bir emanettir; gizlenmesi (*ketm-i ilm*) haramdır. Faydalı bilgi bırakmak kesintisiz iyiliktir (*sadaka-i câriye*). | Duraklama dönemlerinde *"ehil olmayan bilmesin / sır"* gerekçesiyle bilgi dar zümrelere hapsedildi; modern dönemde ise statü ve klik aracına dönüştü. |
| **Hristiyanlık** | *"Işığınızı kile altına saklamayın, herkes görsün"* (Matta 5:15); hakikat tüm insanlığa açık olmalıdır. | Orta Çağ boyunca metinler yalnızca Latince tutularak okuma ve yorumlama tekeli ruhban sınıfına bağlandı; matbaa ve Reform bu kapalı kodu kırdı. |
| **Yahudilik** | Öğrenmek ve sorgulamak ibadettir; metinler tartışmaya ve şerhe açıktır (*Talmud* ve ikili tartışma kültürü *Havruta*). | Cemaat içi yazılı kültür ve bilgi aktarımı olağanüstü güçlü tutuldu; ancak dış dünyaya karşı kapalı sınırlar ve yoğun iç-grup korumacılığı gelişti. |
| **Hinduizm & Budizm** | Budizm'de bilginin (*Dharma*) paylaşımı maddi bağıştan üstündür. Hinduizm'de ise kutsal bilgi kozmik düzenin parçasıdır. | Hinduizm'de kast sistemiyle kutsal metinlere (*Veda*) erişim yalnızca Brahman sınıfına verildi; Budizm buna tepki olarak bilgiyi yerel dillerle halka açtı. |

### 3.2. İslam Geleneği: "Sadaka-i Câriye" ve "Ketm-i İlm" Paradoksu

İslam düşüncesi, kavramsal olarak **açık kaynak felsefesine en yakın** teolojik zemine sahiptir:

* **Açık Kaynağın Teolojik Karşılığı (*Sadaka-i Câriye*):** İslam'da insan vefat ettikten sonra bile amel defterini açık tutan üç temel kaynaktan biri *"kendisinden faydalanılan ilim"*dir. Günümüz dünyasında bir mühendisin yazdığı açık kaynak kütüphaneyi, hazırladığı teknik dokümantasyonu veya kamuya açtığı bir dersi binlerce insanın kullanması, bu ilkenin modern karşılığıdır. Bilgi, **zekâtı verilmesi gereken** bir emanet olarak görülür.
* **Bilgiyi Gizleme Yasağı (*Ketm-i İlm*):** Hadis ve fıkıh literatüründe, sorulduğu halde faydalı bilgiyi gizlemek şiddetle kınanır; *"Kim bildiği bir ilmi gizlerse kıyamet günü ateşten bir gem ile gemlenir"* uyarısı, bilginin tekelleştirilmesine karşı doğrudan bir bariyerdir.
* **Vakıf ve Şerh/Haşiye Geleneği:** İslam medeniyetinin yükseliş çağında (Beytülhikme, Nizamiye Medreseleri, Endülüs) bilgi vakıf kurumlarıyla ücretsiz hale getirilmiş; eski metinlerin üzerine yeni yorumlar ekleyen **şerh ve haşiye** geleneği, modern yazılımdaki `fork` ve `Pull Request` mekanizmasına benzer bir kolektif inşa kültürü yaratmıştır.
* **İnsanlar Ne Yaptı?** Siyasi ve ekonomik duraklama dönemlerinde **lonca sırları, icazet tekelleri ve batıni "sır" kültürü** baskın hale geldi. *"Hikmeti ehlinden başkasına açmayın"* ilkesi zamanla *"bildiğini kimseye öğretme ki yerini kapmasınlar"* pragmatizmine yozlaştı. Bugün kampüslerdeki *"çıkmış soruyu saklama"* refleksi, bu yozlaşmış geleneğin sekülerleşmiş halidir.

### 3.3. Hristiyanlık: "Kapalı Kaynak Ruhbanlık"tan Reform'a

* **Din Ne Diyor?** İncil metinleri bilginin ve ışığın gizlenmesini değil, en yüksek yere konulup herkesi aydınlatmasını öğütler.
* **İnsanlar Ne Yaptı?** Batı Roma İmparatorluğu'nun çöküşünden sonra Kilise, okuma-yazma ve el yazması kütüphane (*scriptorium*) tekelini eline geçirdi. Yüzyıllar boyunca kutsal metinlerin yerel dillere çevrilmesi yasaklandı; çünkü **kaynak kod (Latince metin) kapalı tutulursa**, yorumlama yetkisi ve siyasi otorite yalnızca aracı kurumda (ruhban sınıfında) kalıyordu.
* **Kırılma:** 15. yüzyılda matbaanın icadı ve 16. yüzyılda Martin Luther'in metinleri halk diline çevirmesi, tarihin en büyük **"kaynak kodu halka açma" (open-source) devrimlerinden** biri oldu. Metin kamuya açılınca okuryazarlık hızla arttı ve bu tartışma kültürü zamanla Batı'nın açık bilim akademilerine dönüştü.

### 3.4. Yahudilik: "Havruta" ve Kolektif Code Review Kültürü

* **Din Ne Diyor?** Yahudi geleneğinde kutsal metni tek başına sessizce okumak yerine, bir partnerle karşılıklı tartışarak, itiraz ederek ve yeni yorumlar ekleyerek okumak (**Havruta**) esastır.
* **İnsanlar Ne Yaptı?** Bu gelenek, **Talmud** adı verilen devasa bir kolektif arşiv doğurdu. Talmud'un sayfa düzeni bile bugünkü **Git versiyon kontrol sistemine** benzer: Sayfanın ortasında ana metin (*Mişna*) yer alır, etrafında ise farklı yüzyıllarda yaşamış bilgelerin birbirine verdiği cevaplar, itirazlar ve şerhler (bir nevi *Pull Request* ve *Code Review* geçmişi) bulunur. Ancak bu paylaşım kültürü tarihsel olarak **cemaat içi (in-group)** sınırlarla çevrili kalmış, dışarıya karşı kapalı bir dayanışma ağına dönüşmüştür.

### 3.5. Hint ve Doğu Gelenekleri: Kast Tekeli vs. Halkın Dili

* **İnsanlar Ne Yaptı?** Klasik Hindu toplumunda Brahman sınıfı, kutsal Sanskritçe metinleri (*Veda*) öğrenme ve öğretme hakkını **doğuştan gelen bir kast tekeline** dönüştürdü. Alt kastların bu metinleri okuması veya dinlemesi yasaktı; bu durum bilgiyi katı biçimde dondurdu.
* **Tepki:** Budizm bu bilgi tekeline karşı bir isyan olarak doğdu. Buda, elitlerin dili olan Sanskritçe yerine halkın konuştuğu yerel dillerde (*Pali*) vaaz verdi ve *"Dharma armağanı (bilgi paylaşımı) bütün maddi armağanları aşar"* diyerek bilgiyi kamulaştırdı.

### 3.6. Sentez: İnsanlar Neden İnandıkları Dinlerin Tam Tersini Yapar?

1. **Bolluk Teolojisine Karşı Kıtlık Sosyolojisi:** Dinler *bolluk* varsayımıyla konuşur (*"paylaşırsan bereketi artar"*). Güvencesiz toplumlar ise *kıtlık* psikolojisiyle hareket eder (*"bildiğimi verirsem ayrıcalığım biter, işimi veya notumu kaybederim"*).
2. **Bireysel Kurtuluş Odaklı Tüketim:** Pek çok insan dini de tıpkı açık kaynak yazılım gibi **tüketici** zihniyetiyle yaşar. Kendi bireysel kurtuluşu için ritüelleri tüketir; ancak toplumun ortak faydasına (*vakıf / kamusal bilgi*) kalıcı bir eser bırakma sorumluluğunu genellikle üstlenmez.
3. **Kutsallığın İktidar Kalkanı Yapılması:** İnsanlar bencilliklerini meşrulaştırmak için kutsal kavramları araçsallaştırır. Aslında *kıskançlık* veya *güç tutkusu* olan bilgi saklama huyu; "sır", "hikmet", "mahremiyet" veya "liyakat" gibi kelimelerin arkasına gizlenir.

---

## 4. Kapalı Kutu Mühendisliği: Üniversite Eğitimindeki Yapısal Kökler

> *"Bir zanaatkârı yetiştirmenin yolu ona yalnızca hazır aletleri kullandırmak değil, o aletlerin nasıl dövüldüğünü göstermektir."*

Açık kaynak üretiminin zayıf kalması mezuniyet sonrası ortaya çıkan anlık bir tercih değil; üniversite sıralarında dört yıl boyunca işlenen alışkanlıkların doğal sonucudur:

1. **"Kodunu Gizle, Kopya Sayılır" Refleksi:** Akademik ölçme sistemi çoğunlukla bireysel rekabet ve intihal korkusu üzerine kuruludur. Öğrenciye ilk günden itibaren *"kodunu kimseyle paylaşma, public GitHub deposuna atma, `odev_final_v3.zip` olarak teslim et"* kuralı öğretilir. Açık kaynağın ruhu olan **şeffaflık ve ortak geliştirme** refleksi daha başlamadan bastırılır.
2. **Kod Okuma (Code Reading) ve Mimari Eksikliği:** Müfredatlar ilk yıllarda tek dosyalık (`main.c`) küçük algoritmalar yazmakla, son yıllarda ise hazır kütüphaneleri (`import ...`) birbirine bağlayarak arayüzlü proje teslim etmek arasında sıkışır. Başka mühendislerin yıllar içinde yazdığı yüz bin satırlık gerçek bir projeyi indirip mimarisini kavrama ve o yapıya küçük bir parça ekleme pratiği genellikle eksiktir.
3. **Modern İşbirliği Araçlarının Müfredat Dışı Kalması:** Git iş akışları, `fork`, `rebase`, temiz `commit` geçmişi, `Issue` takibi ve `Code Review` adabı teorik derslerin gölgesinde kalır. Teknik bariyeri aşamayan öğrenci küresel bir projenin kapısını çalmaktan çekinir.
4. **Sınav Odaklılık ve Merakın Törpülenmesi:** Kâğıt üzerinde kod yazmaya ve geçmiş yıl sorularını ezberlemeye dayalı ders geçme sistemi, kullanılan derleyicinin, ağ protokolünün veya işletim sistemi çekirdeğinin kaputunun altına bakma merakını azaltır.
5. **Akademinin Yayın-Odaklı Kapalı Döngüsü:** Akademik yükselme kriterleri ağırlıklı olarak makale ve bildiri sayısına endekslidir. Kamu kaynaklarıyla (TÜBİTAK, BAP vb.) geliştirilen yazılım projelerinin kodları proje bittiği gün çoğunlukla rafa kalkar; **Google Summer of Code (GSoC)** gibi küresel açık kaynak programlarına öğrenci hazırlayan akademik ekosistem sınırlıdır.

---

## 5. Devrecilik ve Çıkmış Soru Ekonomisinin Sosyolojik Anatomisi

> *"Bilgi tekeli, kurumsal yetkinin bulunmadığı yerde gayriresmî iktidar üretmenin en eski aracıdır."*

Üniversite bölümlerinde geçmiş sınav sorularının (*çıkmışlar*) herkesin erişebileceği kamusal bir arşive konmak yerine **"üst sınıflarla iyi geçin, çevreni genişlet, el altından bul"** mekanizmasıyla dolaşıma sokulması basit bir ihmal değildir. Sosyolojide **Bilgi Asimetrisi** ve **Kapı Bekçiliği (Gatekeeping)** olarak adlandırılan bu yapı, altı temel dinamik üzerinden kendini yeniden üretir:

### 5.1. Yapay Hiyerarşi ve Gayriresmî Patronaj İlişkisi
Normal şartlarda 3. sınıf öğrencisinin 1. sınıf öğrencisi üzerinde hiçbir resmi yetkisi yoktur. Ancak sınavı geçmenin anahtarı olan PDF arşivi elinde tutulduğunda, öğrenci bir anda **gayriresmî bir otoriteye** dönüşür. Sorular kamuya açılırsa pazarlık gücü ortadan kalkacağı için bilgi; biat, sosyal yakınlık, kantin sohbeti ve minnet karşılığında dağıtılan bir ödüle dönüştürülür.

### 5.2. Bağıl Değerlendirme (Çan Eğrisi) ve "Sıfır Toplamlı Oyun" Psikolojisi
Çan eğrisi sistemi, aynı sınıftaki öğrencileri birbirinin yol arkadaşı değil doğrudan **rakibi** haline getirir. *"Sorular herkesin eline geçerse sınıf ortalaması yükselir, çan yukarı kayar ve ben daha düşük harf notu alırım"* korkusu, bilgiyi kamusal alandan çekip kapalı WhatsApp/Telegram gruplarına hapseder.

### 5.3. Pierre Bourdieu ve Sosyal Sermaye Sınırları (Kabilecilik)
Sosyolog **Pierre Bourdieu**'nün *sosyal sermaye* kavramıyla bakıldığında; el altındaki soru arşivi kampüsteki mikro grupların (belirli yurt çevreleri, hemşehri grupları, kapalı öğrenci topluluğu klikleri) sınırlarını çizen görünmez bir duvardır. Yatay geçişle gelenler, içe dönük öğrenciler veya kampüs siyasetinin dışında duranlar sistemli olarak dışlanır. Akademik başarı, liyakatten kopup **sosyal uyumluluğun ödülüne** dönüşür.

### 5.4. Akademisyenin Zımni Ateşkesi
Dünyadaki pek çok saygın üniversitede öğretim üyeleri son yılların sınav sorularını ve çözümlerini ders sayfasında kendileri yayımlar. Bizde ise her dönem sıfırdan özgün soru hazırlamak yerine eski soru havuzunun rakamlarını değiştirip tekrar soran akademisyenler ile arşivi el altından kullanan öğrenciler arasında görünmez bir anlaşma vardır: Sorular kamuya açılıp hocanın gözüne sokulmaz, hoca da yeraltı dolaşımına müdahale etmez.

### 5.5. Düşük Güven Kültürü ve "Enayi Durumuna Düşme" Korkusu
Kurumsal güvenin zayıf olduğu yapılarda bir kaynağı karşılıksız kamuya açmak çoğu zaman "saflık" olarak kodlanır. *"Ben bulmak için o kadar uğraştım, millet hiç emek vermeden hazıra mı konsun?"* refleksi nedeniyle her yeni nesil, önceki neslin kurduğu kapalı devre sistemi yıkmak yerine sıra kendine geldiğinde o iktidarın parçası olmayı seçer.

### 5.6. Tarihsel Lonca Hafızasının Kampüsteki Yansıması
Osmanlı esnaf loncalarındaki *"ustaya yıllarca hizmet etmeden meslek sırrına erememe"* (icazet) geleneği, modern üniversite kampüsünde biçim değiştirerek *"üst devreye biat etmeden çıkmış sorulara erişememe"* kültürü olarak yaşamaya devam etmektedir.

---

## 6. Küresel Akademi Modelleri: Açık Kaynakta Lider Ülkelerin Dizgesi

Açık kaynak ekosisteminde önde gelen ülkelerin üniversiteleri yazılımı kapalı bir sınav ödevi değil; **bilimsel doğrulanabilirliğin temeli, akademik yükselme kriteri ve ulusal teknoloji stratejisinin ana taşıyıcısı** olarak konumlandırır.

### 6.1. Altı Ülke / Havzanın Akademik Tez ve Dizge Karşılaştırması

| Ülke / Havza | Akademinin Temel Tezi | Kurumsal Dizge ve Teşvik Mekanizması | Öğrenci ve Sınav Kültürü |
| :--- | :--- | :--- | :--- |
| **ABD** | *"Kodu kapalı bir makale bilim değil, yalnızca reklamdır."* | Üniversite OSPO'ları, NSF açık kod politikası ve JOSS (kodun hakemli makale sayılması). | MIT OCW / Stanford gibi açık ders portalları; ödevlerin kamuya açık GitHub portföyüne dönüşmesi. |
| **Birleşik Krallık** | *"Araştırma yazılımcısı teknisyen değil, bilimsel keşfin ortak yazarıdır."* | **RSE** (Research Software Engineer) akademik kadrosu ve SSI bakım fonları. | Dış Denetçi (*External Examiner*) sistemi ve kütüphane portallarında herkese açık sınav arşivleri. |
| **Kıta Avrupası** *(Almanya, İsviçre, Hollanda, AB)* | *"Kamu parasıyla üretilen kod kamuya aittir (*Public Money, Public Code*)."* | **CoARA** terfi reformu, CERN OSPO ve Zenodo (GitHub reposuna kalıcı DOI numarası verilmesi). | Humboldtçu öğrenme özgürlüğü; öğrenci birliklerinin (*Fachschaft*) resmi ve şeffaf sınav arşivleri. |
| **Çin** | *"Açık kaynak, teknoloji ambargolarını aşmanın ve standart kurmanın ulusal kaldıracıdır."* | OpenAtom Vakfı, üniversite-sanayi ortak laboratuvarları ve OSS-Compass metrikleri. | Açık kaynak katkısının doğrudan ders kredisi, mezuniyet şartı ve dev şirket stajı sayılması. |
| **Hindistan** | *"Lisans kiralamak yerine kendi mühendisimizi açık kaynakla eğitip dünyaya ihraç ederiz."* | Bakanlık destekli **FOSSEE** (IIT Bombay) ve ders kitaplarını açık koda çevirme bursları. | 1. sınıftan itibaren GSoC (Google Summer of Code) hazırlık kulüpleri ve yoğun PR kültürü. |
| **Rusya ve Doğu Avrupa** | *"Donanım ve sermaye kıtlığı, saf matematik ve yüksek performanslı açık algoritmalarla aşılır."* | Olimpiyat tabanlı teorik eğitim (ITMO, MIPT, Varşova) ve çekirdek sistem enstitüleri. | Lisanstan itibaren çekirdek veritabanı, derleyici ve ağ projelerine düşük seviyeli kod katkısı. |

### 6.2. Ülke Bazlı Derin İnceleme

* **Amerika Birleşik Devletleri (ABD):** Stanford Üniversitesi'nden **Jon Claerbout** ve **David Donoho**'nun ortaya attığı **Tekrarlanabilir Araştırma (Reproducible Research)** tezi ABD akademisinin omurgasıdır: *"Hesaplamalı bilim alanındaki bir makale bilimsel çalışmanın kendisi değildir; yalnızca o çalışmanın reklamıdır. Asıl bilimsel eser, o sonuçları üreten yazılım ortamının ve kaynak kodunun tamamıdır."* **Johns Hopkins, UC Santa Cruz, Carnegie Mellon** gibi üniversitelerde kurulan **Üniversite OSPO**'ları akademisyenlerin lisans/topluluk yükünü üstlenirken; *Journal of Open Source Software (JOSS)* yazılım repolarını hakemli bilimsel yayın olarak tesciller. MIT OCW ve Stanford ders portallarında geçmiş sınavlar ve çözümler zaten hocalar tarafından yayımlandığı için devrecilik tekeli oluşmaz.
* **Birleşik Krallık (İngiltere):** 2012'de **Software Sustainability Institute (SSI)** öncülüğünde üniversitelerde makale yazma baskısı olmadan doğrudan açık kaynak araştırma yazılımı geliştiren kadrolu **RSE (Research Software Engineer)** akademik kariyer basamağı kuruldu. Araştırma konseyleri mevcut açık kaynak bilimsel kütüphanelerin sürdürülebilirliğine milyonlarca sterlinlik bakım fonu (*Research Software Maintenance Fund*) ayırır. **Dış Denetçi (*External Examiner*)** sistemi sayesinde geçmiş sınav kâğıtları merkezi kütüphane sisteminde tüm öğrencilere açık tutulur.
* **Kıta Avrupası (Almanya, İsviçre, Hollanda, Fransa):** Avrupa Üniversiteler Birliği ve 800'den fazla kurumun imzaladığı **CoARA** anlaşması, akademisyenlerin yalnızca makale sayısına göre terfi ettirilmesi düzenini değiştirerek **açık kaynak yazılım üretimi ve açık veri seti paylaşımını** doğrudan akademik terfi kriteri haline getirdi. **CERN OSPO** açık donanım ve yazılım standartları üretirken, **Zenodo** GitHub repolarına kalıcı DOI numarası verir. Alman teknik üniversitelerinde (TU Münih, TU Berlin, RWTH Aachen) bölüm öğrenci temsilcilikleri (**Fachschaft**), sınav çıkışında derlenen soruları (*Gedächtnisprotokolle*) kurumsal şeffaflıkla tüm öğrencilere eşit sunar.
* **Çin:** Sanayi ve Bilgi Teknolojileri Bakanlığı destekli **OpenAtom Vakfı**; **Tsinghua, Pekin Üniversitesi ve Çin Bilimler Akademisi (CAS)** ile ortak müfredatlar yürütür. Açık kaynak geliştirme zorunlu ve kredili mühendislik dersidir; öğrencilerin OpenHarmony, Alibaba veya DeepSeek ekosistemlerine kabul ettirdikleri `Pull Request`'ler doğrudan ders kredisi, mezuniyet şartı ve staj/iş teklifi sayılır. **OSS-Compass** platformu üniversitelerin açık kaynak katkı hacmini ulusal ölçekte ölçer.
* **Hindistan:** Eğitim Bakanlığı fonuyla **IIT Bombay** profesörleri tarafından yönetilen **FOSSEE** projesi, binlerce mühendislik fakültesinin laboratuvarlarını pahalı ticari yazılımlardan Python, Scilab, OpenFOAM ve FreeCAD gibi açık kaynak araçlara geçirdi. *Textbook Companion* burslarıyla ders kitaplarındaki örnekleri açık kaynak koda dönüştüren öğrenci ve akademisyenlere devlet bursu verilir. Bu altyapı sayesinde Hindistan, **Google Summer of Code (GSoC)** programına dünyada en fazla öğrenci gönderen ülkedir.
* **Rusya ve Doğu Avrupa:** ITMO, MIPT ve Varşova Üniversitesi gibi kurumlarda arayüz ve popüler çatı ezberi yerine derleyici tasarımı, işletim sistemi çekirdeği, kriptografi ve dağıtık veritabanı mimarisine odaklanılır. Donanım kıtlığından doğan derin matematik ve optimizasyon disiplini, **Nginx, Kotlin ve ClickHouse** gibi küresel açık kaynak altyapılarını doğurmuştur.

---

## 7. Bilim Felsefesi ve Epistemoloji Perspektifinden Açık Kaynak

![Merton CUDOS Normları ve Açık Bilim Pusulası](gorseller/merton-cudos.svg)
*Robert K. Merton'ın CUDOS normları: Komünalizm, Evrenselcilik, Çıkarsızlık ve Örgütlü Şüphecilik.*

Açık kaynak yalnızca bir yazılım lisanslama tercihi değil, **bilimsel bilginin doğasına ilişkin epistemolojik bir duruştur**:

* **Robert K. Merton ve CUDOS Normları:** Bilim sosyolojisinin kurucusu Merton, sağlıklı bir bilgi üretim ekosisteminin dört temel norma dayandığını belirtir:
  1. **Communalism (Komünalizm):** Bilgi tüm topluluğun ortak mirasıdır; gizlilik bilimsel ilerlemenin düşmanıdır.
  2. **Universalism (Evrenselcilik):** Bir kodun veya fikrin değeri, kimin yazdığına (statüsüne, devresine, çevresine) göre değil, teknik doğruluğuna göre ölçülür.
  3. **Disinterestedness (Çıkarsızlık):** Bilgi üretimi dar zümre çıkarlarının üzerinde tutulur.
  4. **Organized Skepticism (Örgütlü Şüphecilik):** Her kod ve iddia, topluluğun eleştirel incelemesine (*Code Review* / *Peer Review*) açık olmalıdır.
* **Karl Popper ve Yanlışlanabilirlik:** Popper'a göre bir kuramı güçlü kılan şey dokunulmazlığı değil, **hatalarını ortaya çıkaracak eleştirilere açık olmasıdır**. Kapalı kaynak yazılım ve gizli tutulan ders arşivleri, hatalarını topluluk gözünden saklayarak kendini çürümeye mahkûm eder.
* **Eric S. Raymond — Katedral ve Pazar:** Merkeziyetçi, hiyerarşik ve yalnızca seçilmişlerin erişebildiği **Katedral** modeli (lonca sırları, kapalı kurumlar, devrecilik arşivleri), yerini herkesin görebildiği, katkı verebildiği ve hataları anında onarabildiği **Pazar** modeline (açık kaynak ekosistemine) bırakmak zorundadır.

---

## 8. Sosyolojik Kök Neden Analizi: Neden Kırıldık ve Nasıl Düzeliriz?

### 8.1. Donanım Sağlam, Teşvik İşletim Sistemi Hatalı
Biyolojik, genetik veya kaderci anlamda **"bozuk" değiliz.** İnsan davranışını bir yazılım gibi düşündüğümüzde: Türkiye'de yetişip üniversite sıralarında kodunu saklayan veya sistemin dışına itilen aynı genç mühendis, CERN'e, Avrupa'daki bir açık bilim laboratuvarına veya küresel bir açık kaynak vakfına adım attığı anda dünyanın en üretken katkı sunucularından birine dönüşebiliyor. Sorun "donanımda" (insanımızda) değil, üzerinde çalıştığımız **"kurumsal teşvik ve güven işletim sisteminde."**

### 8.2. Tarihsel Başlangıç: Yüksek Yüz Yüze İmece, Düşük Güven Yarıçapı
Tarihsel olarak Anadolu ve Osmanlı toplumunda **küçük ölçekli, yüz yüze güvene dayalı dayanışma** (imece kültürü, vakıf müesseseleri, mahalle dayanışması, Ahilik) çok güçlüydü. Ancak bu güven hiçbir zaman **anonim, kurumsal ve ölçeklenebilir bir kamusal güvene** dönüşemedi. Güven hep **"tanıdık çemberi"** (hemşehri, lonca, ocak, cemaat, devre) içinde kaldı; çemberin dışındakiler ise potansiyel rakip veya tehdit olarak kodlandı.

### 8.3. Son Dönem Kırılmasını Tetikleyen Dört Sosyolojik Dinamik
* **Dışlayıcı Kurumlar ve Liyakat Erozyonu:** İktisatçı **Daron Acemoğlu**'nun *kapsayıcı ve dışlayıcı kurumlar* ayrımıyla bakıldığında; kuralların herkese eşit işlemediği, emeğin ve niteliğin değil *"çevrenin ve sadakatin"* ödüllendirildiği yapılarda birey rasyonel olarak savunmaya geçer. Sistem adalet vadetmiyorsa bilgiyi paylaşmak "enayilik", saklamak ise "hayatta kalma sigortası" haline gelir.
* **Kronik Kıtlık ve Güvencesizlik Psikolojisi:** Sürekli ekonomik dalgalanmalar ve gelecek kaygısı toplumda derin bir **kıtlık zihniyeti (scarcity mindset)** yaratır. Yarınından emin olan birey uzun vadeli ortak faydaya yatırım yaparken; gelecek kaygısı yaşayan birey zihinsel olarak daralır ve elindeki lokmayı korumaya odaklanır.
* **Hızlı Kentleşme ve Norm Boşluğu (Anomi):** Köyden kente hızlı göç sürecinde geleneksel mahalle/imece denetimi çözüldü; ancak yerine evrensel kent ve kurum ahlakı tam yerleşemedi. Sosyolog **Émile Durkheim**'ın **anomi** olarak tanımladığı bu kuralsızlık aralığında *"gemisini kurtaran kaptandır"* zihniyeti normalleşti.
* **Eleyici Sınav Maratonu:** Milyonlarca gencin dar kontenjanlar için birbirini elemek zorunda bırakıldığı sınav sistemi, dayanışmayı erken yaşta zedeler. Arkadaşını *"yol arkadaşı"* değil *"sıralamada geçmen gereken rakip"* olarak kodlayan eğitim modelinden açık kaynak gönüllülüğü kendiliğinden çıkmaz.

### 8.4. Çıkış Yolu: Sistem Nasıl Yeniden Derlenir?
1. **Ödül Mimarisini Tersine Çevirmek:** İyi niyet temennileriyle değil, teşvikleri değiştirerek dönüşüm sağlanır. Bir bölümde geçmiş sınav soruları kamuya açık bir GitHub deposuna yüklendiği an, o sorular üzerinden güç devşiren devrecilik tekeli işlevini yitirir. Akademide açık kaynak yazılıma ve açık ders materyaline terfi puanı verildiğinde kurumsal davranış hızla değişir.
2. **Güven Yarıçapını Genişletmek (Anonim Liyakat):** Sadece *"bizim masadan / bizim gruptan"* olana değil, tanımadığımız insanlara da **ortak kurallar ve şeffaf çıktılar** üzerinden güvenmeyi öğrenmeliyiz. GitHub'da bir katkıcının memleketine, devresine veya çevresine bakılmaz; gönderdiği kodun kalitesine, testine ve dokümantasyonuna bakılır.
3. **Şeffaf "Mikro Adacıklar" (Pazar Modeli) İnşa Etmek:** Bütün sistemin bir gecede değişmesini beklemek yerine; şeffaf çalışan öğrenci mühendislik takımları, tüm notlarını kamuya açan üniversite grupları ve kodunu saklamayan geliştirici toplulukları kurmak gerekir. Şeffaf adacıklar daha hızlı öğrendiği ve daha az hata yaptığı için zamanla kapalı devre yapılar rekabet edemeyip çözülür.

---

## 9. Katedralden Pazara: Çok Katmanlı Dönüşüm Protokolü

![Katedral ve Pazar: Kapalı Devre vs. Açık Kaynak](gorseller/katedral-ve-pazar.svg)
*Sol: Kapalı devre, kapı bekçiliği ve epistemik kıtlık (Katedral). Sağ: Şeffaf paylaşım, kolektif üretim ve epistemik bolluk (Pazar).*

```mermaid
flowchart LR
    subgraph K["Kapalı Devre (Kıtlık)"]
        K1["Gizli Bilgi / İç Çatal"] --> K2["Kapı Bekçiliği & Devrecilik"]
        K2 --> K3["Düşük Güven & Teknik Borç"]
        K3 --> K1
    end

    subgraph P["Açık Protokol (Bolluk)"]
        P1["Kamusal Bilgi / Upstream PR"] --> P2["Örgütlü Şüphecilik (Code Review)"]
        P2 --> P3["Bileşik Kalite & Küresel İtibar"]
        P3 --> P1
    end

    K -. "Teşvik Reformu + Açık Arşiv" .-> P
```

| Katman | Somut Eylem Adımları | Beklenen Yapısal Etki |
| :--- | :--- | :--- |
| **Bireysel Geliştirici** | • Kütüphane hatasında `node_modules` / `site-packages` içine girip kaynak kodu okumak.<br>• Dokümantasyon düzeltmesi, birim testi veya tekrarlanabilir `Issue` gibi mikro katkılarla başlamak.<br>• Ders notlarını ve araçları temiz `README` ile kamuya açmak (*Learn in Public*). | Tüketici psikolojisinden çıkıp küresel mühendislik standardı ve teknik otorite kazanmak. |
| **Öğrenciler ve Kulüpler** | • Kapalı mesajlaşma gruplarındaki dağınık PDF'ler yerine bölüme özel açık GitHub ders/sınav arşivleri kurmak.<br>• Takım projelerinde "çalışıyor mu?" yerine okunabilirlik, test ve açık lisans kriteri uygulamak. | Kampüsteki bilgi asimetrisini ve devrecilik tekelini tek hamlede ortadan kaldırmak. |
| **Akademisyenler ve Bölümler** | • Geçmiş sınav sorularını ve çözüm anahtarlarını ders web sayfasında resmen yayımlamak.<br>• Açık kaynak katkısını veya açık portföy üretimini ders çıktısı ve bitirme projesi saymak. | Ezberci sınav ekonomisini bitirip öğrencileri gerçek dünya yazılım üretimine hazırlamak. |
| **Şirketler ve Kurumlar** | • Hukuk ve güvenlik onaylarını standartlaştıran **Açık Kaynak Program Ofisi (OSPO)** kurmak.<br>• Mühendislerin kullandıkları açık kaynak araçlara mesai içinde `upstream PR` göndermesine izin vermek. | Kurum içi "kirli yama" maliyetini düşürmek ve küresel mühendislik yeteneğini çekmek. |

---

## 10. Kampüsler İçin Açık Ders ve Sınav Arşivi Mimarisi

![Kampüs Açık Ders ve Sınav Arşivi](gorseller/kampus-acik-arsiv.svg)
*Ortak bir açık kitaptan dallanan versiyon kontrollü kampüs arşivi: herkes için eşit, doğrulanabilir ve devredilebilir bilgi.*

Herhangi bir üniversite bölümünde **bilgi tekelini kırmak** ve öğrencilere gerçek `Git / Pull Request` pratiği kazandırmak için kullanılabilecek standart açık arşiv dizin yapısı:

```text
bolum-acik-arsiv/
├── README.md                     # Arşivin manifestosu, kullanım kuralları ve ders kataloğu
├── CONTRIBUTING.md               # Yeni sınav, ders notu veya çözüm eklemek için PR rehberi
├── LICENSE                       # CC BY-SA 4.0 (Bilginin daima açık kalmasını garanti eder)
├── .github/
│   └── PULL_REQUEST_TEMPLATE.md  # Katkıların standart formatta gelmesini sağlayan şablon
├── 1-sinif/
│   ├── algoritma-ve-programlama/
│   │   ├── ders-notlari/
│   │   │   └── hafta-01-giris.md
│   │   ├── cikmis-sorular/
│   │   │   ├── 2024-guz-vize.md
│   │   │   └── 2025-bahar-final.md
│   │   └── cozumler/             # Öğrencilerin PR ile geliştirdiği açıklamalı çözümler
│   └── ...
├── 2-sinif/
│   ├── veri-yapilari/
│   └── isletim-sistemleri/
├── 3-sinif/
│   └── ...
└── araclar/
    └── pdf-to-markdown.py        # Taranmış sınav kâğıtlarını temiz Markdown'a çeviren betik
```

> **Hızlı Kurulum:** Kendi bölümünüz için bu yapıyı tek komutla oluşturmak, `LICENSE` dosyasını eklemek ve ders kataloğunu hazırlamak için:
> ```bash
> python araclar/arsiv-olustur.py -u "Üniversite Adı" -b "Bölüm Adı" --ders "1:Algoritma ve Programlama"
> ```
> Ayrıntılı kurulum, telif/KVKK kontrol listesi ve *Gedächtnisprotokoll* yöntemi için [`rehberler/kampus-arsiv-baslangic.md`](rehberler/kampus-arsiv-baslangic.md) rehberine, şablonun kendisine ise [`sablonlar/bolum-acik-arsiv/`](sablonlar/bolum-acik-arsiv/) dizinine göz atabilirsiniz.

> **Hukuki ve Etik Güvence Protokolü:** Arşive telif hakkı ihtilafı doğurabilecek kapalı kurum dokümanları yerine; öğrencilerin kendi tuttukları ders notları, sınav sonrası ortak hafızayla derlenen soru özetleri ve öğrencilerin kendi yazdığı özgün çözüm anlatımları eklenmelidir.

---

## 11. Açık Kaynak ve Açık Bilgi Lisanslama Matrisi

Bilginin yeniden tekelleştirilmesini önlemek için üretilen eserin türüne uygun açık lisans seçimi kritik öneme sahiptir:

| Lisans Türü | Kullanım Alanı | Temel Koşul | Tekelleşmeye Karşı Koruma Düzeyi |
| :--- | :--- | :--- | :--- |
| **MIT / BSD** | Yazılım kütüphaneleri, araçlar | Atıf yapılması yeterlidir; türev projeler kapalı kaynak yapılabilir. | Düşük (Maksimum ticari benimsenme odaklı) |
| **Apache 2.0** | Kurumsal yazılım ve AI altyapıları | Atıf + açık patent lisansı sağlar. | Orta (Patent trollerine karşı koruma sağlar) |
| **GNU GPLv3 / AGPLv3** | Çekirdek yazılımlar, ağ servisleri | Kodu değiştiren veya ağ üzerinden sunan herkes kaynak kodu açık tutmak zorundadır. | Çok Yüksek (*Copyleft* — bilginin kapatılmasını engeller) |
| **CC BY-SA 4.0** | Ders notları, arşivler, manifestolar | Atıf verilmeli ve türetilen tüm çalışmalar aynı açık lisansla paylaşılmalıdır. | Çok Yüksek (Bilgi havuzunun açık kalmasını garanti eder) |

---

## 12. Disiplinlerarası Okuma ve Referans Bibliyografyası

### Sosyoloji, Kurumsal İktisat ve Ortak Mallar
* **Elinor Ostrom** — *Governing the Commons: The Evolution of Institutions for Collective Action*: Ortak malların trajedisinin devlet veya piyasa tekeli olmadan, öz-örgütlenmeli topluluk kurallarıyla nasıl aşılabileceğinin Nobel ödüllü analizi.
* **Daron Acemoğlu & James A. Robinson** — *Why Nations Fail (Ulusların Düşüşü)*: Kapsayıcı ve dışlayıcı kurumların toplumların üretim, yenilik ve güven mimarisini nasıl belirlediği.
* **Pierre Bourdieu** — *The Forms of Capital (Sermaye Biçimleri)*: Ekonomik sermaye dışındaki *sosyal* ve *kültürel sermayenin* gruplar arası dışlama, klikleşme ve statü üretme mekanizmaları.
* **Mancur Olson** — *The Logic of Collective Action*: Büyük gruplarda ortak fayda üretiminin neden "bedavacı problemi" nedeniyle tıkandığının iktisadi temelleri.

### Yazılım Felsefesi ve Mühendislik Kültürü
* **Eric S. Raymond** — *The Cathedral and the Bazaar (Katedral ve Pazar)*: Merkeziyetçi kapalı yazılım geliştirme ile açık topluluk tabanlı üretimin karşılaştırması.
* **Richard M. Stallman** — *Free Software, Free Society*: Yazılım özgürlüğünün teknik bir detay değil, temel bir toplumsal özgürlük ve dayanışma meselesi olduğu tezi.
* **Nadia Eghbal** — *Working in Public: The Making and Maintenance of Open Source Software*: Modern açık kaynak ekosisteminin görünmeyen emeği, sürdürülebilirlik krizleri ve geliştirici dinamikleri.

### Bilim Tarihi, Akademi ve Epistemoloji
* **Robert K. Merton** — *The Sociology of Science*: Bilimsel bilginin kamusallığı (*CUDOS* normları) ve öncelik hakkı mekanizması.
* **Karl Popper** — *The Logic of Scientific Discovery (Bilimsel Araştırmanın Mantığı)*: Şeffaflık, eleştirel rasyonalizm ve yanlışlanabilirlik.
* **Jon Claerbout & David Donoho** — *WaveLab and Reproducible Research*: Hesaplamalı bilimlerde kaynak kodu açık olmayan makalenin yalnızca reklam olduğu tezi.
* **Elizabeth L. Eisenstein** — *The Printing Press as an Agent of Change*: Matbaanın Avrupa'daki bilgi tekellerini nasıl parçaladığının tarihsel incelemesi.

### İlahiyat ve Kadim Gelenekler
* **İmam Gazâlî** — *İhyâu Ulûmi'd-Dîn (İlim Kitabı)*: İlmin zekâtı, paylaşılmasının farziyeti ve bilgiyi gizlemenin (*ketm-i ilm*) ahlaki sorumluluğu.
* **George Makdisi** — *The Rise of Colleges: Institutions of Learning in Islam and the West*: İslam medeniyetindeki vakıf medreseleri, *icazet* ve *şerh* geleneğinin Batı üniversite sistemine etkileri.

---

## 13. Katkıda Bulunma ve Protokol Yönetişimi

**Açık İlim Protokolü**, eleştirdiği kapalı bilgi kültürünün aksine herkesin katkısına açıktır. Yeni bir tarihsel vaka, sosyolojik gözlem, ülke akademisi analizi, teolojik/felsefi referans veya kampüs arşiv şablonu eklemek için:

```bash
git clone https://github.com/bahattinyunus/acik-ilim-protokolu.git
cd acik-ilim-protokolu
git checkout -b katki/yeni-analiz
```

1. Depoyu çatallayın (`Fork`) ve kendi çalışma dalınızı oluşturun.
2. Değişikliklerinizi kaynakları ve atıflarıyla birlikte anlaşılır bir Türkçe ile ekleyin.
3. Açıklayıcı bir commit mesajıyla kaydedin (`git commit -m "Ekle: Osmanlı vakıf kütüphaneleri analizi"`).
4. Dalınızı gönderin (`git push origin katki/yeni-analiz`) ve bir **Pull Request** açın.

Ayrıntılı katkı kuralları için [CONTRIBUTING.md](CONTRIBUTING.md), ilk açık kaynak katkınız için [İlk PR Rehberi](rehberler/ilk-pr-rehberi.md), topluluk ilkeleri için [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), sürüm geçmişi için [CHANGELOG.md](CHANGELOG.md) ve lisans metni için [LICENSE](LICENSE) dosyalarını inceleyebilirsiniz.

---

## 14. Kaynak Gösterme (Atıf)

Bu çalışmaya akademik metinlerde, sunumlarda veya açık arşivlerinizde atıf yapmak için GitHub'daki **"Cite this repository"** düğmesini (bkz. [`CITATION.cff`](CITATION.cff)) veya aşağıdaki kısa biçimi kullanabilirsiniz:

```bibtex
@misc{cetin2026acikilim,
  author       = {Çetin, Bahattin Yunus},
  title        = {Açık İlim Protokolü: Kapalı Devre Kültüründen Kamusal Akıl Mimarisine},
  year         = {2026},
  version      = {2.0.0},
  publisher    = {GitHub},
  url          = {https://github.com/bahattinyunus/acik-ilim-protokolu}
}
```

> *Bu metin **CC BY-SA 4.0** lisansı ile kamuya armağan edilmiştir. Kaynak göstermek ve türevlerini aynı açıklıkla paylaşmak koşuluyla kopyalanabilir, çoğaltılabilir ve geliştirilebilir.*

---

<p align="center">
  <em>“İnsan bu dünyaya ilim ve dua vasıtasıyla tekemmül etmek için gelmiştir.”</em><br>
  <sub>— Bediüzzaman Said Nursî</sub>
</p>
