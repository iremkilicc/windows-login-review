# Tasarım incelemesi — 9 Aralık 2026 (0.3.1 sonrası)

Bu belge önce araştırma notu olarak yazıldı; öncelik 1 önerileri ve 2c maddesi 0.4.0
adayında uygulandı (aşağıda "0.4.0'da uygulananlar"). 0.4.2'nin yerleşim kararları
aşağıda ayrı bölümde. Yayın, lisans ve dil kararları açıktır.

## Kapsam ve yöntem

- Benzer uygulamaların Splunkbase sayfaları ve herkese açık ekran görüntüleri incelendi.
  Uygulamalar indirilmedi veya kurulmadı. Görsel, kod veya metin kopyalanmadı; yalnızca
  genel tasarım kalıpları not edildi.
- Kendi ekranımız için canlı görüntü alınamadı: yerel Splunk oturumu kapalıydı.
  Değerlendirme `work/build_dashboard.py` ve üretilen XML üzerinden yapıldı.

## İncelenen uygulamalar

| Uygulama | Yapan · lisans | Ekran türü (gözlem) | Öne çıkan kalıplar |
|---|---|---|---|
| Windows Security Operations Center (Splunkbase 647) | Bireysel geliştirici · CC BY 3.0 | Klasik | Her konu ayrı sayfa. Üstte zaman seçici, önce "zamana göre" grafik, sonra kullanıcı/sunucu kırılımı, en altta panel içi metin filtreli ayrıntı tablosu. |
| InfoSec App for Splunk (4240) | Splunk · Splunk General Terms | Klasik, koyu tema | Menü konu gruplarına ayrılmış. Arka planı renkli büyük sayaçlar ve hemen altında ilgili liste. "User Investigation": tek kullanıcı + zaman girişi, başarı/başarısızlık zaman grafiği, tabloda satır içi mini trend (sparkline), en altta açılır ham olaylar. Sayılarda yoğunluğa göre hücre rengi. |
| Active Directory Monitoring App (9377) | Bireysel geliştirici · Splunk third-party EULA | Dashboard Studio, koyu tema | Başlık altında tek cümle açıklama. Filtre çubuğu + Submit. Ekran içi sekmeler. Panel başlığının altında tek satır "ne gösterir, neden önemli". Durum hücreleri renkli; sayaçlarda küçük alt yazı. |
| Windows Event Code Analysis (10501, Kasım 2026) | Bireysel/küçük geliştirici · Apache 2.0 | Dashboard Studio, koyu tema | Üstte "buradan başla" satırı: kırmızı sayaç incelenmeye değer, panele tıkla ham olaya git. Sayaç başlığında olay kodu ("Failed Logons (4625)"). Panellerde MITRE ATT&CK teknik kimliği. Olay kodu, logon type ve hata nedeni sade dille. Ayrı "Data Health" ekranı hangi tespitin veri eksikliğinden çalışamadığını gösteriyor. |

**Rakip notu:** Windows Event Code Analysis'in "Windows Authentication" ekranı kapsam olarak
bizimkine çok yakın: başarı/başarısızlık grafiği, hata nedenine göre dağılım, brute force /
password spraying kaynakları, logon type, uzak giriş yayılımı ve "başarısızlıktan sonra başarı".
Bizi ayırabilecek noktalar: her satırda yazılı gerekçe, bağlamı koruyan ayrı kanıt ekranı,
açıkça yazılmış sınırlar ve masum açıklamalar, beklenen sonuçları olan tekrarlanabilir eğitim
verisi ve (korunursa) Türkçe arayüz. Bu bir onay tahmini değildir.

## Tekrarlayan tasarım kalıpları

1. Üstte tek satır "nasıl okunur / buradan başla" yönlendirmesi.
2. Sayaç satırı: başlıkta olay kodu, rengin anlamı var (dikkat = kırmızı/turuncu, sorun yok = nötr/yeşil).
3. Sayaçların hemen altında başarı/başarısızlık zaman grafiği.
4. Her panelde başlık + tek satır açıklama.
5. Önce bulgu tabloları, ham ayrıntı en sonda.
6. Sayılarda yoğunluk rengi; bazı tablolarda satır içi trend.
7. Tıklama → ayrıntı ekranı veya ham olay.
8. Konular sekmelerle veya ayrı sayfalarla ayrılıyor.
9. Veri sağlığı ayrı ve görünür tutuluyor.
10. Koyu tema yaygın ama zorunlu değil.

## Mevcut ekranımızın değerlendirmesi

**Güçlü yanlar:** Bulgu tablolarında gerekçe sütunu; bağlamı koruyan kanıt ekranı; Submit ile
kontrollü çalışma; sabit eşik listeleri; gerçek veri ve eğitim ayrımı; sınırların açıkça yazılması.

**Tasarım zayıflıkları:**

- Z1 — Sıralama: En kritik tablo ("Hatalardan sonra başarı") 5. satırda, zaman grafiği 6. satırda.
  Analist ilk bakışta bulguyu görmüyor.
- Z2 — Sayaçlar renksiz ve bağlamsız.
- Z3 — Veri sağlığı tek satırlık bir tablo olarak tam genişlik kaplıyor; sıfırken yer işgal ediyor,
  sıfırdan büyükken dikkat çekmiyor.
- Z4 — Sütun adları teknik (`deneme`, `hesap_sayisi`, `onceki_hatalar`, `sure_saniye`, `event_id`,
  `logon_type`). 5 dakikalık tablolarda `_time` değerinin dilim başlangıcı olduğu yazmıyor.
- Z5 — Açıklamalar en altta uzun paragraflarda; panel başına açıklama yok.
- Z6 — IP/hesap tablolarında yoğunluk rengi veya trend yok; Başarılı/Başarısız hücreleri renksiz.
- Z7 — Kanıt ekranında zaman çizelgesi grafiği yok; özet bir tablo; `_raw` uzun metin olarak tablo
  hücresinde.
- Z8 — "5 dakikada birden çok hesap" tablosunda diğer bulgu tablolarındaki gerekçe sütunu yok.
- Z9 — Her panel ayrı tam arama çalıştırıyor (genel bakışta 11, kanıt ekranında 2). Bu tasarımdan
  çok performans konusu; düzen değişikliğiyle birlikte ayrıca değerlendirilmeli.

## Dashboard Studio değerlendirmesi

Kaynak: Splunk Enterprise 10.6 resmî belgeleri (help.splunk.com). "Doğrulanamadı" yazan
maddeler resmî belgede bulunamadı; topluluk yanıtları kanıt sayılmadı.

| İşlev | Klasik (bugün) | Dashboard Studio | Not |
|---|---|---|---|
| Yalnızca Submit ile çalışma | Var (`autoRun=false`) | Var (`submitButton`, yüklemede çalıştırmama) | Yalnızca kaynak düzenleyicide ayarlanıyor; ilk sürümü doğrulanamadı. |
| `\|s`, `\|u` token filtreleri | Var | Aynı filtreler var | 10.0'dan itibaren URL bağlantılarında kaçış varsayılan; satır token'ı `$row.alan.value$` olur. |
| Satırdan kanıt ekranına `form.*` ile geçiş | Var | `linkToDashboard` (9.0+) veya özel URL | DS'de URL'den `form.*` ile giriş doldurma belgelenmemiş: **en büyük risk.** |
| Tek değer, tablo, çizgi grafik | Var | Karşılıkları var | Tek değerde trend/sparkline ve dinamik renk var. |
| Panel içi HTML açıklama | Var | Markdown'a dönüşür | DS Markdown HTML desteklemiyor; dönüşüm kısmi. |
| Panelden CSV dışa aktarma | Var | Var (9.1+) | Satır sınırı doğrulanamadı. |
| Temel/zincir arama | Var | Var | İkisinde de dönüştürmeyen temel aramada 500.000 olay sınırı. |
| AppInspect | `version="1.1"` geçiyor | DS'ye özel kontrol listelenmemiş | `version="2"` kabulü doğrulanamadı. |

DS özelliklerinin en düşük Splunk sürümleri: CSV dışa aktarma ve zincir aramalar 9.1,
sekmeler 9.4, varsayılan URL kaçışı 10.0, sütun bazlı tablo etkileşimi 10.6.

**Kullanımdan kaldırma durumu:** 10.0–10.6 sürüm notlarında ve Cloud 10.8 notlarında Simple XML
için kaldırma tarihi yok. Splunk Lantern, klasik ekranların değil yalnızca klasik PDF
dışa aktarmanın kullanımdan kaldırıldığını belirtiyor (9.4'ten beri, tarihsiz). HTML
dashboard 10.4'te kaldırıldı, `version="1.0"` ekranlar 10.4'te yüklenmiyor, klasik özel
görselleştirmeler 10.6'da kullanımdan kaldırıldı. Bizim ekranlar bunların hiçbirini
kullanmıyor (1.1, HTML dashboard yok, özel görselleştirme yok, PDF değil CSV).

**Sonuç:** Şimdilik klasikte kalmak düşük riskli. DS'ye geçiş; üreticinin JSON üretecek
şekilde yeniden yazılmasını, kanıt bağlantılarının belgelenmemiş bir yönteme dayanmasını,
panel açıklamalarının Markdown'a dönmesini ve en düşük desteklenen sürümün yükselmesini
getirir. Kazanç: ekran içi sekmeler, koşullu göster/gizle, daha esnek yerleşim ve PNG
dışa aktarma. Bu tasarım hedeflerinin hiçbiri DS'yi zorunlu kılmıyor. Geçiş istenirse önce
10.6.2.5'te tek bir kaynak/hedef ekran çiftiyle Submit, URL ile giriş doldurma, CSV ve
AppInspect denenmeli. 0.4.0 klasikte kaldı.

## Öneri — klasik ekranda kalarak, JavaScript/CSS olmadan

Öncelik 1 sayıları değiştirmez; yalnızca düzen ve görünümü değiştirir.

| # | Değişiklik | Kalıp | Mevcut işlevlere etkisi |
|---|---|---|---|
| 1a | Sıralama: sayaçlar → yönlendirme satırı → zaman grafiği → bulgular (hata sonrası başarı, yoğun hata, çok hesap) → IP/hesap listeleri → veri sağlığı → son kayıtlar → sınırlar | 1, 3, 5 | SPL aynı. `check_and_package.py` sıra dizini (`searches[8]`) güncellenmeli. |
| 1b | Sayaç renkleri ve alt yazıları | 2 | Yalnızca görünüm seçenekleri. |
| 1c | Panel başına tek satır açıklama; uzun sınırlar en altta kalır | 4 | Metin değişikliği. |
| 1d | Hücre renkleri: Başarısız/Başarılı, sayı sütunlarında yoğunluk | 6 | Yalnızca görünüm seçenekleri. |
| 1e | Okunur sütun adları | — | Risk: drilldown `$row.account$` ve `$row.src_ip$` alan adına bağlı. Bu iki alan teknik adıyla kalmalı ya da bağlantılar birlikte güncellenmeli. CSV dışa aktarım başlıkları değişir. |

Öncelik 2 yeni arama veya SPL değişikliği getirir; canlı test gerektirir.

| # | Değişiklik | Etkisi |
|---|---|---|
| 2a | Kanıt ekranına dakikalık başarı/başarısızlık grafiği ve sayaç şeridi | Arama sayısı artar; kontrol betiği güncellenir. |
| 2b | IP/hesap tablolarına satır içi trend | `stats` değişir; toplamlar aynı kalmalı. |
| 2c | Çok hesap tablosuna gerekçe sütunu | Tek `eval` eklenir. |
| 2d | İsteğe bağlı: MITRE ATT&CK bağlam etiketi (T1110 Brute Force, T1110.003 Password Spraying, T1078 Valid Accounts), "ilgili olabilir, kanıt değildir" diliyle | İçerik kararı; README sınırlarıyla uyumlu yazılmalı. |

Öncelik 3 ayrı karar gerektirir: sekmeler, temel arama (base search) ile arama sayısını
azaltma, koyu tema, arayüz dili.

## 0.4.0'da uygulananlar

- 1a — Sıra: sayaçlar ve veri sağlığı → "Önce bakın · hatalardan sonra başarılı giriş" →
  5 dakikalık bulgular → saatlik grafik → IP/hesap listeleri → en yeni 100 olay → sınırlar.
- 1b — Sayaçlarda olay kodu alt yazısı; başarısız giriş sayısı sıfırsa yeşil, değilse turuncu
  (karar değil, inceleme işareti).
- 1c — Her bulgu panelinin içinde tek satır açıklama; alttaki sınırlar kısaltıldı.
- 1d — Sonuç sütununda Başarısız/Başarılı rengi; sayı sütunlarında yoğunluk rengi; veri
  sağlığında sıfırdan büyük değer turuncu.
- 1e — Okunur sütun adları. Boşluklu alan adlarının satır token'larında güvenilir çalıştığı
  doğrulanamadığı için kanıt bağlantıları değişmedi: `account` ve `src_ip` sonuçlarda gizli
  tutuluyor (`<fields>`), ekranda "Hesap" ve "Kaynak IP" kopyaları görünüyor. Zaman
  sütunları "2026-12-09 17:01:40" biçiminde ve kullanıcının Splunk saat diliminde.
- 2c — Çok hesap tablosuna gerekçe sütunu.
- Kanıt ekranı: okunur özet ve olay sütunları, panel açıklamaları ve inceleme sırası listesi.
- Uygulanmayanlar: 2a (kanıt zaman grafiği), 2b (trend), 2d (MITRE etiketleri), öncelik 3.
  Arama sayısı değişmedi (genel bakış 11, kanıt 2).

## 0.4.2 — yerleşim ve okunabilirlik (10 Aralık 2026)

Kullanıcı tasarım ayrıntılarını bana bıraktı. 0.4.1 ekranı 1440 px'te ölçüldü; ana
sorunlar şunlardı:
- Sayaç satırı 234 px'ti, çünkü veri sağlığı notu satırı uzatıyordu.
- İki 5 dakikalık tablo yan yana duruyordu. Çok hesap tablosu hesap başına bir satır
  yazdığı için satır 1738 px'e çıkıyordu; yanındaki panel boş kalıyordu.
- Filtreler 220 px genişlikteydi ve iki satıra yayılıyordu.
- Başlık açıklaması iki satırdı.
- Splunk'ın 960 px en küçük gövde genişliği yüzünden 820 px'te sayfa 155 px yana taşıyordu.

Kararlar:
- Klasik ekranda kalındı. JavaScript eklenmedi. Arama, filtre, eşik ve bağlantı
  mantığı değişmedi.
- Sayaçlara `height=80`, grafiğe `height=230` verildi. Açıklama ve panel notları tek
  cümleye indi; ayrıntı "Sınırlar ve yorum" bölümüne taşındı.
- İki 5 dakikalık bulgu tam genişlikte ayrı satırlara alındı. Denenen hesaplar
  `mvjoin(hesaplar,", ")` ile tek satırda virgülle gösteriliyor. Bu yalnızca gösterimi
  değiştiriyor; hesap sayısı ve satırlar aynı.
- Aralık, yazı boyutu ve dar ekran kuralları küçük bir `<style>` bloğunda. Blok, her
  ekranın en alttaki HTML panelinde ("Sınırlar ve yorum" / "İnceleme sırası") duruyor;
  böylece panel sırası ve kontrol betiğinin dizinleri değişmedi.
  - Bu bloğun önceki "JavaScript/CSS olmadan" önerisinden ayrılan tek yanı stil
    kullanması.
  - Neden: düzen seçenekleri (yükseklik, satır bölme) tek başına filtre satırını,
    tablo dolgusunu ve dar ekran taşmasını çözmüyor.
  - Splunk bloğu kaldırırsa ekranlar varsayılan görünümle çalışmaya devam ediyor
    (canlı sayfada blok boşaltılarak denendi; yönetici ayarıyla denenmedi).
- Bloğa `<`, `>` ve `&` yazılmıyor: ElementTree bunları kaçışlı yazar, HTML içindeki
  `<style>` ise kaçışı çözmez. `check_and_package.py` bunu ve script olmadığını denetliyor.
- Dar ekran kuralları:
  - 1100 px altı: sayaçlar 2×2. Splunk hücrelere `flex: 1 1 0%` verdiği için
    `flex-basis` de eziliyor.
  - 900 px altı: tablo yazısı 12 px. İlk dört sütun kırılabiliyor; tarih en az
    80 px, böylece tirelerden bölünmüyor.
  - 760 px altı: paneller alt alta, filtreler 200 px.
  - `body{min-width:0}` sayfa taşmasını kaldırıyor.
  - Splunk'ın clearfix sözde öğeleri flex düzende 10 px boşluk açtığı için gizlendi.
- Kanıt ekranında ham kayıt sütunu en az 180 px. Bu sınır olmadan dar ekranda tek
  harflik sütuna sıkışıp tabloyu 4700 px'e uzatıyordu. 820 px'te bu tablo kendi içinde
  83 px yana kayıyor; 9 sütun bu genişliğe sığmıyor.

Ölçümler (eğitim verisi, varsayılan filtreler):

| Ekran | 0.4.1 | 0.4.2 |
|---|---|---|
| Genel bakış 1440 px, sayfa yüksekliği | 4206 px | 2722 px |
| Başlık / filtre alanı / sayaç satırı | 90 / 134 / 234 px | 60 / 70 / 170 px |
| 5 dakikalık bulgular | Yan yana 1738 px | Alt alta 317 + 479 px |
| Genel bakış 820 px | 960 px genişlik (155 px taşma), 5093 px yükseklik, 3 tablo iç kaydırmalı | Taşma yok, 3870 px, iç kaydırma yok |
| Kanıt ekranı 820 px | 960 px genişlik, olay tablosu 1018/784 px | Taşma yok, olay tablosu 720/637 px |

Ekran görüntüleri: `docs/ekran-goruntuleri/once-0.4.1-*.jpg` ve `sonra-0.4.2-*.jpg`
(aynı veri, aynı filtreler, aynı pencere boyutu).

## Değişmemesi gerekenler ve test planı

- Eğitim sonuçları: 4170 / 3620 / 550; eksik hesap 7, eksik IP 8; beş "hata sonrası başarı" adayı.
- Submit ile çalışma (`autoRun=false`), `|s` ve `|u` filtreleri, drilldown'da zaman aralığının taşınması.
- Gerçek veri ekranının seçili zaman aralığıyla sınırlı çalışması ve `_time` değiştirmemesi.
- Her değişiklikten sonra: `check_and_package.py` güncellemesi, AppInspect, kullanıcının oturum
  açtığı Splunk'ta canlı test (hesap+IP birlikte testi dahil) ve yeni ekran görüntüleri.

## Açık kararlar

- Klasik ekranda iyileştirme mi, Dashboard Studio mu?
- Hangi öncelik grubu uygulanacak?
- MITRE ATT&CK etiketleri eklensin mi?
- Tema ve arayüz dili.

## Kaynaklar

- https://splunkbase.splunk.com/app/647
- https://splunkbase.splunk.com/app/4240
- https://splunkbase.splunk.com/app/9377
- https://splunkbase.splunk.com/app/10501
- https://help.splunk.com/en/splunk-enterprise/infosec-app-for-splunk
- https://help.splunk.com/en/splunk-enterprise/release-notes-and-updates/release-notes/10.0/deprecated-features/deprecated-and-removed-in-version-10.0
- https://help.splunk.com/en/splunk-enterprise/release-notes-and-updates/release-notes (10.4, 10.6 deprecated-features)
- https://help.splunk.com/en/splunk-enterprise/create-dashboards-and-reports/dashboard-studio/10.6/whats-new-in-dashboard-studio
- https://help.splunk.com/en/splunk-enterprise/create-dashboards-and-reports/dashboard-studio/10.6/make-dashboards-dynamic-and-interactive/interactions/linking-interactions
- https://help.splunk.com/en/splunk-enterprise/create-dashboards-and-reports/dashboard-studio/10.6/visualizations/markdown
- https://help.splunk.com/en/splunk-enterprise/create-dashboards-and-reports/simple-xml-dashboards/10.6/simple-xml-reference
- https://help.splunk.com/en/splunk-enterprise/create-dashboards-and-reports/simple-xml-dashboards/10.6/table-visualizations/table-column-simple-xml
- https://lantern.splunk.com/Splunk_Platform/Product_Tips/Extending_the_Platform/Classic_dashboard_export_deprecation_FAQ
- Boşluklu alan adı token'ları için yalnızca topluluk yanıtları bulundu (resmî kaynak yok):
  https://community.splunk.com/t5/Dashboards-Visualizations/How-to-access-token-having-space/m-p/609931

Erişim tarihi: 9 Aralık 2026. Splunkbase sayfaları ve sürüm bilgileri değişebilir.
