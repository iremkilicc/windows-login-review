# Test raporu — 0.2.2

Tarih: 7 Aralık 2026. Ortam: Windows üzerinde Splunk Enterprise 10.6.2.5. Kaynak: kullanıcı tarafından paylaşılan dashboard sonuç metni. Bu rapor doğrudan otomatik tarayıcı testi değildir.

## Doğrulanan sonuçlar

| Kontrol | Beklenen | Görülen | Sonuç |
|---|---:|---:|---|
| Toplam | 4170 | 4170 | Geçti |
| Başarılı 4624 | 3620 | 3620 | Geçti |
| Başarısız 4625 | 550 | 550 | Geçti |
| Eksik hesap | 7 | 7 | Geçti |
| Eksik kaynak IP | 8 | 8 | Geçti |
| Yoğun hata: lab_target | 7 ayrı günde 30 | 7–13 Aralık, her gün 30 | Geçti |
| Yoğun hata: lab_deniz | 10 | 10 | Geçti |
| Çoklu hesap: 203.0.113.100 | Her gün 10 hesap / 10 hata | 7 ayrı günde 10 / 10 | Geçti |
| Çoklu hesap: 203.0.113.30 | 3 hesap / 3 hata | 3 / 3 | Geçti |
| Hata sonrası başarı | 5 kayıt | 5 kayıt | Geçti |
| lab_target başarıları | 7, 9, 11, 13 Aralık; 30 hata / 100 saniye | Aynı | Geçti |
| lab_deniz başarısı | 10 hata / 120 saniye | Aynı | Geçti |
| Başarıdan sonra hata kontrolü | lab_order_test başarı tablosuna girmemeli | Girmedi | Geçti |

Saatler Türkiye saatine çevrilmiş olarak görüldü. Örneğin 14:01:40 UTC, 17:01:40 olarak gösterildi. Zaman grafiği araması tamamlandı; grafiğin çizimi metin çıktısından görsel olarak doğrulanmadı.

## Bekleyen kontroller

- Hesap ve IP filtreleri ayrı ayrı ve birlikte.
- Düzeltilmiş zaman üzerinde dar tarih filtresi.
- Sonuç üretmemesi gereken filtre.
- Gerçek Windows Security logları, farklı alan biçimleri ve indexed zaman modu.
- Büyük veri performansı, çok kullanıcılı yetkilendirme ve üretim koşulları.

## Kalan testler — tek oturumda

Her satır için Submit seçin. Index soc_login_lab; mod Eğitim CSV; aksi belirtilmedikçe All time.

| Hesap | IP | Zaman | Beklenen toplam / başarılı / başarısız |
|---|---|---|---|
| lab_deniz | * | All time | 11 / 1 / 10 |
| * | 198.51.100.20 | All time | 11 / 1 / 10 |
| lab_deniz | 198.51.100.20 | All time | 11 / 1 / 10 |
| olmayan_lab_hesabi | * | All time | 0 / 0 / 0 |
| * | * | Türkiye saati 09.12.2026 00:00 dahil – 10.12.2026 00:00 hariç | 593 / 517 / 76 |

Dar tarih testinde zaman seçicinin arayüz biçimine uyun; testten sonra All time ve * filtrelerine dönün. Bu beklenen sayılar Python ile fixture üzerinden hesaplandı; canlı filtre sonucu henüz alınmadı.

## 0.3.0 — kullanıcı ekranlarından doğrulananlar

Kullanıcının paylaştığı eğitim ekranında: 4170 toplam, 3620 başarı, 550 hata;
eksik hesap 7, eksik IP 8, ayrıştırılamayan zaman 0.

Kullanıcının paylaştığı eğitim kanıt ekranında kaynak IP 198.51.100.20 seçili:
11 toplam / 1 başarı / 10 hata / 1 cihaz. Kronolojik kayıtlar, ham veri,
Başarısız sonucu ve Ağ giriş türü görüldü. IP tablosundan kanıt ekranına geçiş
kullanıcı akışında çalıştı. Diğer filtre, eşik ve tarih testleri tamamlanmış
sayılmaz. 198.51.100.100 için 214/4/210 beklentisi henüz sonuçla doğrulanmadı.

9 Aralık 2026: otomatik canlı test başlangıcında in-app browser Splunk giriş
sayfasındaydı. Oturum açılmadan yeni canlı test sonucu kaydedilmedi.

## 9 Aralık 2026 — canlı tarayıcı testleri

Oturum açıldıktan sonra mevcut kurulu eğitim ekranında doğrulandı:

| Kontrol | Gözlenen sonuç |
|---|---|
| Hesap lab_deniz, tüm zaman | 11 toplam / 1 başarı / 10 hata |
| lab_deniz, hata eşiği 5 | 10 hatalı burst ve 10 hata sonrası 120 saniyede başarı |
| lab_deniz, hata eşiği 20 | Burst ve hatalardan sonra başarı tablosu boş |
| olmayan_lab_hesabi | 0 / 0 / 0 |
| Kaynak IP 198.51.100.100 | 214 / 4 / 210; tek hedef hesap lab_target |
| 9 Aralık 00:00–10 Aralık 00:00 (Türkiye), tüm hesap/IP | 593 / 517 / 76 |
| Aynı gün farklı hesap eşiği 20 | Çok hesap tablosu boş |
| Varsayılanlara dönüş (* / *, tüm zaman, eşikler 5 ve 3) | 4170 / 3620 / 550 |

Sayaç değerleri ekranda çizilen SVG metninden; diğer tablolar DOM'dan okundu.
Metin alanlarından sonra Tab ile değer uygulandı ve Submit seçildi.
Tarih seçicide Apply düğmesinin otomasyon click eylemi başarısız olunca Enter
ile onaylandı; seçilen yerel tarih sınırları ekranda doğrulandı.

Kurulu paketin sürüm dosyasına erişim reddedildi. Bu çalışma mevcut kurulu
uygulamanın canlı kanıtıdır; 0.3.1 arşivinin kurulduğunu kanıtlamaz.
Gerçek Windows logları, Linux/API kontrolleri ve son paket yükseltmesi açık.

## 9 Aralık 2026 — 0.4.0 canlı test

Kurulum: kullanıcı `dist/soc_login_review-0.4.0.tar.gz` paketini Upgrade app ile
yükledi. Manage Apps satırı: `soc_login_review`, sürüm **0.4.0**, Enabled. Kurulu
sürüm bu kez doğrulandı. 0.3.1 kurulu sürüm olarak hiç doğrulanmadı; 0.4.0 onun
yerine kuruldu.

Ortam: Splunk Enterprise 10.6.2.5 (Windows), uygulama içi tarayıcı, 1600×1000
görünüm, index `soc_login_lab`. Sayaçlar SVG metninden, tablolar DOM'dan okundu.
Beklenen sayılar fixture CSV'den Python ile hesaplandı.

### Eğitim ana ekranı — varsayılanlar (* / *, All time, eşikler 5 ve 3)

| Panel | Gözlenen |
|---|---|
| Sayaçlar | 4,170 / 3,620 / 550. Alt etiketler: "4624 + 4625 · seçili aralık", "Olay kodu 4624", "Olay kodu 4625". Başarısız turuncu. |
| Veri sağlığı | Hesap alanı boş 7, IP alanı boş 8, Zamanı okunamayan 0 |
| Önce bakın · hatalardan sonra başarılı giriş | 5 satır: lab_target / 198.51.100.100 için 7, 9, 11, 13 Aralık 17:01:40 (30 hata, 100 sn); lab_deniz / 198.51.100.20 için 7 Aralık 12:12:00 (10 hata, 120 sn). Gerekçe sütunu dolu. |
| 5 dakikada yoğun başarısız giriş | 8 satır: lab_target 7–13 Aralık her gün 30; lab_deniz 10 |
| 5 dakikada birden çok hesabı deneyen IP | 8 satır: 203.0.113.100 7–13 Aralık 10 hesap / 10 hata; 203.0.113.30 3 / 3 (lab_can, lab_ece, lab_elif) |
| Saatlik grafik | 7–13 Aralık çizildi; Başarılı yeşil, Başarısız turuncu, Y ekseni "Olay sayısı" |
| IP ve hesap listeleri | İlk satırlar 198.51.100.100 210 / 1 ve lab_target 252 / 7 |
| En yeni 100 olay | Sayfalı tablo; Sonuç renkli (Başarılı yeşil, Başarısız kırmızı); giriş türü "Ağ (3)" biçiminde |
| Sınırlar ve yorum | Dört açıklama paragrafı görünüyor |

### Yeni sütunlardan kanıt ekranına geçiş

Her satırda görünen Hesap veya Kaynak IP hücresine tıklandı, kanıt ekranındaki
alanlar okundu, ardından Submit seçildi. Gizli `account` ve `src_ip` alanları
tabloda görünmedi; bağlantı doğru değerleri taşıdı.

| Tıklanan tablo · hücre | Kanıt ekranına gelen | Sonuç (toplam / başarılı / başarısız / cihaz) | Beklenen |
|---|---|---|---|
| Önce bakın · lab_deniz satırı, Hesap | lab_deniz + 198.51.100.20, All time | 11 / 1 / 10 / 1; 10 hata sonra 1 başarı, eskiden yeniye | 11 / 1 / 10 |
| 5 dk yoğun · lab_target satırı, Kaynak IP | lab_target + 198.51.100.100 | 214 / 4 / 210 / 1 | 214 / 4 / 210 |
| 5 dk çok hesap · 203.0.113.30, Kaynak IP | Hesap *, IP 203.0.113.30 | 3 / 0 / 3 / 1; lab_elif, lab_can, lab_ece | 3 / 0 / 3 |
| Kaynak IP listesi · 198.51.100.100 | Hesap *, IP 198.51.100.100 | 214 / 4 / 210 / 1; tek hesap lab_target | 214 / 4 / 210 |
| Hesap listesi · lab_deniz | Hesap lab_deniz, IP * | 11 / 1 / 10 / 1; tek IP 198.51.100.20 | 11 / 1 / 10 |
| En yeni 100 olay · 203.0.113.210 | lab_order_test + 203.0.113.210 | 14 / 7 / 7 / 1 | 14 / 7 / 7 |
| Önce bakın, 9 Aralık filtreli · 198.51.100.100 | lab_target + 198.51.100.100; zaman 1796763600–1796850000, seçici "Dec 9, 2026" | 31 / 1 / 30 / 1 | 31 / 1 / 30 |

Hesap + IP birlikte testi (lab_deniz + 198.51.100.20 → 11 / 1 / 10) bu çalışmayla
kapandı. Altı bağlantılı tablonun hepsi denendi; zaman aralığı da taşındı.

### Filtre, eşik ve tarih

| Kontrol | Gözlenen | Beklenen |
|---|---|---|
| Hata eşiği 20 ve hesap eşiği 20, aynı çalıştırmada, All time | Sayaçlar değişmedi (4,170 / 3,620 / 550). Önce bakın 4 satır ve 5 dk yoğun 7 satır; ikisinde de lab_deniz yok. Çok hesap tablosu "No results found." | lab_deniz düşer, çok hesap boş |
| Hesap olmayan_lab_hesabi | 0 / 0 / 0; bütün tablolar ve grafik "No results found." | 0 / 0 / 0 |
| 09.12.2026 00:00 – 10.12.2026 00:00, Türkiye saati | 593 / 517 / 76; veri sağlığı 1 / 1 / 0; her bulgu tablosunda 1 satır | 593 / 517 / 76 |
| Varsayılanlara dönüş (parametresiz adres) | Girdiler soc_login_lab, *, *, 5, 3, All time; 4,170 / 3,620 / 550; bulgu tabloları 5 / 8 / 8 satır | 4170 / 3620 / 550 |

Tarih bu kez zaman seçici arayüzüyle değil, adres parametresiyle verildi
(`form.period.earliest=1796763600`, `form.period.latest=1796850000`). Seçici
aralığı "Dec 9, 2026" olarak gösterdi.

### Normal ekran duman testi

`login_overview`: index windows_security, Last 24 hours, Submit. 12 panel açıldı,
hata mesajı görülmedi. Sayaçlar 0 / 0 / 0, tablolar "No results found.". Veri
sağlığında beklendiği gibi yalnızca iki sütun var. `login_investigation`: Submit
sonrası özet 0 / 0 / 0 / 0, olay tablosu boş. Bu Splunk'ta windows_security
index'inde veri yok; bu bir gerçek veri testi değildir.

Tarayıcı konsolundaki 404 hataları Splunk'ın kendi
`configs/conf-limits/structured_data_service` isteğinden geliyor; uygulama
dosyalarından gelen bir hata görülmedi.

### Bulgu

- Filtre hiç olay döndürmediğinde Veri sağlığı panelindeki "Zamanı okunamayan"
  hücresi 0 yerine boş görünüyor (olmayan_lab_hesabi testi). Neden:
  `sum(time_parse_failed)` boş kümede değer üretmez. Aynı sorgu 0.3.1 paketinde de
  var; 0.4.0 ile gelmedi. Önerilen düzeltme: `count(eval(time_parse_failed=1))`.
  Henüz uygulanmadı.

### Açık kalanlar

- Gerçek Windows Security logu ve indexed zaman modu (log kaynağı kararı bekliyor).
- Linux/API AppInspect kontrolleri.
- Panelden CSV dışa aktarma, zaman seçicinin arayüzden kullanımı (aşağıda yapıldı).
- Büyük veri performansı, çok kullanıcılı yetkilendirme.

## 9 Aralık 2026 — 0.4.1 adayı ve ek testler

0.4.1 iki düzeltme içerir. Paket henüz Splunk'a kurulmadı; ekranlarda canlı
doğrulama, kullanıcı paketi yükledikten sonra yapılacak.

1. Veri sağlığı: "Zamanı okunamayan" `sum(time_parse_failed)` yerine
   `count(eval(time_parse_failed=1))` ile sayılır; sonuç yokken boş değil 0 görünür.
2. Saatlik grafik: `cont=false` yerine `cont=true` ve `| fillnull value=0`. Eski
   sorgu yalnızca olay olan saatleri üretiyordu; çizgi gece boyunca boş saatlerin
   üzerinden düz bir eğimle birleşiyordu. Şimdi ilk ve son olay arasındaki boş
   saatler 0 olarak çizilir. Panel notu ve README bir sıfırın log toplama kesintisi
   de olabileceğini söyler.

`work/check_and_package.py` artık hiçbir sorguda `sum(` kabul etmiyor ve grafik
sorgusunda `cont=true` ile `fillnull value=0` arıyor. 0.4.0 paketi bu iki kontrole
takılıyor. Paket farkı yalnızca bu sorgular, grafik notu, kanıt ekranı açıklaması,
sürüm ve belge dosyalarında.

### Kurulumdan önce Splunk aramasıyla doğrulama

Üretilen 0.4.1 sorguları token değerleri yerine konarak Search uygulamasında
çalıştırıldı (index soc_login_lab, 0 – +10y):

| Sorgu | Gözlenen | Beklenen (CSV'den Python ile) |
|---|---|---|
| Veri sağlığı, hesap olmayan_lab_hesabi | 0 / 0 / 0; üç hücre dolu | 0 / 0 / 0 |
| Saatlik grafik, * / *, tüm zaman | 153 saatlik satır; 90'ı 0 ile dolduruldu; toplam 4170 olay; ilk 2026-12-07 12:00, son 2026-12-13 20:00 | 153 / 90 / 4170 |
| Saatlik grafik, olmayan_lab_hesabi | 0 satır; panel "No results found." gösterir | Sahte sıfır çizgisi yok |

### Eşikler tek tek (kurulu 0.4.0, eğitim ekranı, All time)

Bu panellerin sorguları 0.4.1'de değişmedi.

| Hata eşiği | Hesap eşiği | Önce bakın | 5 dk yoğun | 5 dk çok hesap |
|---|---|---|---|---|
| 10 | 3 | 5 (lab_target, lab_deniz) | 8 | 8 |
| 20 | 3 | 4 (lab_target) | 7 | 8 |
| 30 | 3 | 4 (lab_target) | 7 | 8 |
| 50 | 3 | No results | No results | 8 |
| 5 | 5 | 5 | 8 | 7 (203.0.113.100) |
| 5 | 10 | 5 | 8 | 7 (203.0.113.100) |
| 5 | 20 | 5 | 8 | No results |

Sınır değerleri dahil: lab_deniz tam 10 hatayla eşik 10'da, lab_target tam 30 hatayla
eşik 30'da, 203.0.113.100 tam 10 hesapla hesap eşiği 10'da kalıyor. Sayaçlar her
koşuda 4,170. Hesap eşiği 20 açılır listeden seçilip Submit ile, diğerleri adres
parametresiyle verildi.

### Zaman seçici arayüzden

Zaman aralığı → Date & Time Range → Between 12/9/2026 00:00:00.000 ve
12/10/2026 00:00:00.000 → Apply → Submit. Seçici "Dec 9, 2026" gösterdi; adres
`form.period.earliest=1796763600&form.period.latest=1796850000` oldu (Türkiye saati).
Sonuç 593 / 517 / 76, veri sağlığı 1 / 1 / 0, her bulgu tablosu 1 satır. Apply bu kez
fare tıklamasıyla çalıştı.

### CSV dışa aktarma

Panelin Export düğmesi → Export Results (Format CSV) → Export. Splunk isteğe 200 OK
döndü. Ağ kaydında görülen `ERR_ABORTED` burada indirmenin iptal edildiğini sanıp
"diske dosya yazılmadı" diye yazılmıştı; bu yanlıştı. 10 Aralık'ta iki dosyanın da
İndirilenler klasörüne indiği görüldü (aşağıdaki 10 Aralık bölümü). İçerik aynı
export adresi sayfanın içinden okunarak doğrulandı:

- Kanıt ekranı olay tablosu (lab_deniz + 198.51.100.20), dosya adı kanit_lab_deniz:
  `kanit_lab_deniz.csv`, başlık + 11 satır. Sütunlar Zaman, Cihaz, Hesap, Kaynak IP,
  Sonuç, Olay kodu, Giriş türü, Hata nedeni, Ham kayıt; Türkçe karakterler UTF-8.
- Ana ekran "Önce bakın" tablosu, dosya adı boş: Splunk dosyayı arama işi kimliğiyle
  adlandırdı. Başlık + 5 satır; Türkçe sütunların sonunda gizli `account` ve `src_ip`
  sütunları da var (README'deki uyarıyla uyumlu).


### Gözlem: Submit davranışı

Adres form değeri taşımıyorsa paneller "Search is waiting for input..." gösterir ve
Submit bekler. Adres bütün form değerlerini taşıyorsa (kanıt bağlantıları, Submit
sonrası adres, yer imi) Splunk aramaları hemen çalıştırır: kanıt ekranı bağlantıyla
açılınca 11 / 1 / 10 Submit'e basmadan yüklendi. Önceki belgeler "kanıt ekranında
Submit'e basın" diyordu. 0.4.1'de kanıt ekranı açıklaması, README.txt ve kök README
buna göre düzeltildi. Davranışın kendisi değiştirilmedi.

### 0.4.1 kurulduktan sonra yapılacak

Bu dört kontrol 10 Aralık'ta yapıldı; sonuçlar aşağıda.

## 10 Aralık 2026 — 0.4.1 kurulum doğrulaması ve canlı test

Kurulum: kullanıcı `dist/soc_login_review-0.4.1.tar.gz` paketini Upgrade app ile
yükledi (SHA256 `91332fd6…875cd90c`). Manage Apps satırı: Login Review,
`soc_login_review`, **0.4.1**, Enabled. REST `apps/local/soc_login_review` de 0.4.1
döndü. Kurulu dört ekranın XML'i (`data/ui/views`, sahibi nobody, paylaşım app)
üretilen dosyalarla karakter karakter aynı (SHA-256 eşleşti); eski bir yerel kopya
öne geçmiyor.

Ortam: Splunk Enterprise 10.6.2.5 (Windows), uygulama içi tarayıcı, çoğunlukla
1600×1000 görünüm, index `soc_login_lab`. Sayaçlar SVG metninden, tablolar DOM'dan,
grafik verisi panelin arama işinden okundu. Beklenen sayılar fixture CSV'den
Python ile hesaplandı.

### İki düzeltme ekranda

| Kontrol | Gözlenen | Beklenen |
|---|---|---|
| Hesap olmayan_lab_hesabi | Sayaçlar 0 / 0 / 0. Veri sağlığı üç hücrede **0 / 0 / 0** (ekran görüntüsünde de dolu). Grafik ve bütün tablolar "No results found." | Boş hücre yok, sahte sıfır çizgisi yok |
| Varsayılanlar (* / *, All time, 5 ve 3) | 4,170 / 3,620 / 550; veri sağlığı 7 / 8 / 0; bulgu tabloları 5 / 8 / 8 | 0.4.0 ile aynı |
| Saatlik grafik, varsayılanlar | 153 saat, 90'ı 0, toplam 4170, 7 Aralık 12:00 – 13 Aralık 20:00, boş hücre yok. Çizgiler her gece 0'a iniyor; günler arası düz eğim yok. Başarılı yeşil, Başarısız turuncu. | 153 / 90 / 4170 |
| Kanıt ekranı açıklaması | "Bağlantıyla açıldığında sonuçlar hemen yüklenir; filtreyi değiştirirseniz Submit'e basın…" | Yeni metin |

### Filtreler (0.4.1)

| Filtre | Nasıl | Sayaçlar | Veri sağlığı | Bulgu tabloları (önce / 5 dk / çok hesap) | Grafik | Beklenen |
|---|---|---|---|---|---|---|
| Hesap lab_deniz | Alana yazıp Submit | 11 / 1 / 10 | 0 / 0 / 0 | 1 / 1 / yok | 1 saat, 11 olay | 11 / 1 / 10 |
| IP 203.0.113.100 | Alana yazıp Submit | 70 / 0 / 70 | 0 / 0 / 0 | yok / yok / 7 | 145 saat, 138'i 0, 70 olay | 70 / 0 / 70; 145 / 138 |
| Hesap lab_user_0* (joker) | Adres | 1,153 toplam (grafik); 1,068 / 85 | 0 / 0 / 0 | yok / yok / 7 (203.0.113.100) | 152 saat, 96'sı 0 | 1153 / 1068 / 85 |
| lab_target + 198.51.100.100 | Adres | 214 / 4 / 210 | 0 / 0 / 0 | 4 / 7 / yok | 145 saat, 214 olay | 214 / 4 / 210 |
| Hesap LAB_DENIZ (büyük harf) | Adres | 11 / 1 / 10 | 0 / 0 / 0 | 1 / 1 / yok | 1 saat | Splunk aramasında alan değeri büyük/küçük harfe duyarsız |
| IP bilinmiyor | Adres | 8 / 0 / 8 | 0 / 8 / 0 | yok / yok / yok | 152 saat, 8 olay | 8 / 0 / 8 |
| 9–10 Aralık (1796763600–1796936400) | Adres | 1,185 / 1,033 / 152 | 2 / 2 / 0 | 1 / 2 / 2 | 33 saat, 15'i 0 | 1185 / 1033 / 152; 33 / 15 |
| 9 Aralık | Adres | 593 / 517 / 76 | 1 / 1 / 0 | önce bakın 1 (diğer ikisi bu koşuda okunmadı) | 9 saat, hiçbiri 0 değil | 593 / 517 / 76; 9 saat |

Eşikler 0.4.1'de de tek tek denendi (adres parametresiyle): hata 10 → 5 / 8 / 8;
hata 50 → yok / yok / 8; hesap 10 → 5 / 8 / 7; hesap 20 → 5 / 8 / yok. 0.4.0
tablosuyla aynı.

### Kanıt bağlantıları (gerçek tıklama, 0.4.1)

| Tıklanan tablo · hücre | Kanıt ekranına gelen | Sonuç (toplam / başarılı / başarısız / cihaz) | Beklenen |
|---|---|---|---|
| Önce bakın · lab_deniz, Hesap | lab_deniz + 198.51.100.20, All time | 11 / 1 / 10 / 1; 11 olay eskiden yeniye | 11 / 1 / 10 |
| 5 dk yoğun · lab_target satırı, Kaynak IP | lab_target + 198.51.100.100 | 214 / 4 / 210 / 1; liste 200 olayla sınırlı | 214 / 4 / 210 |
| 5 dk çok hesap · 203.0.113.30 | * + 203.0.113.30 | 3 / 0 / 3 / 1; lab_elif, lab_can, lab_ece | 3 / 0 / 3 |
| Kaynak IP listesi · 198.51.100.100 | * + 198.51.100.100 | 214 / 4 / 210 / 1 | 214 / 4 / 210 |
| Hesap listesi · lab_deniz | lab_deniz + * | 11 / 1 / 10 / 1 | 11 / 1 / 10 |
| En yeni 100 olay · 203.0.113.210 | lab_order_test + 203.0.113.210 | 14 / 7 / 7 / 1 | 14 / 7 / 7 |
| Önce bakın, 9 Aralık filtreli · 198.51.100.100 | lab_target + 198.51.100.100; seçici "Dec 9, 2026" | 31 / 1 / 30 / 1 | 31 / 1 / 30 |

Bağlantıyla açılan her kanıt ekranı Submit'e basmadan yüklendi. Kanıt ekranında
hesap * ve IP 203.0.113.100 yazıldığında Submit'e basmadan sonuç değişmedi;
Submit'ten sonra 10 / 0 / 10 / 1 geldi ve 9 Aralık aralığı korundu.

### CSV gerçekten bilgisayara iniyor mu

Evet. Uygulama içi tarayıcıda Export → Export Results (CSV) → Export sonrası dosyalar
`C:\Users\HUAWEI\Downloads` klasörüne yazıldı:

- 9 Aralık'taki iki dışa aktarma: `kanit_lab_deniz.csv` (2.184 bayt, başlık + 11
  satır) ve arama işi kimliğiyle adlandırılan "Önce bakın" dosyası (1.024 bayt,
  başlık + 5 satır, sonda `account` ve `src_ip`). Dosyalar tıklamadan birkaç
  dakika sonra yazılmış.
- 10 Aralık, 0.4.1: `kanit_0_4_1_lab_order_test.csv` (2.902 bayt), tıklamadan
  bir dakikadan kısa süre sonra klasörde (ilk bakışta henüz yoktu). Python ile okundu: geçerli UTF-8, başlık
  Zaman, Cihaz, Hesap, Kaynak IP, Sonuç, Olay kodu, Giriş türü, Hata nedeni, Ham
  kayıt; 14 satır; tek hesap ve tek IP; 7 × 4624, 7 × 4625; eskiden yeniye sıralı;
  gizli sütun yok.

Splunk'ın CSV'si BOM'suz UTF-8 ve CRLF satır sonlu. Excel dosyaya çift tıklanınca
Türkçe karakterleri bozuk gösterebilir; Excel'de Veri → Metinden/CSV'den ile UTF-8
seçilmeli. Bu Splunk'ın dışa aktarma biçimi; uygulama değiştirmiyor. Excel'de
açma denenmedi. Ağ kaydındaki `ERR_ABORTED`, isteğin indirmeye dönüştüğünü gösteriyor.

### Gerçek veri ekranları (duman testi)

`login_overview` (windows_security, Last 24 hours, adresle): 12 panel, hata yok;
sayaçlar 0 / 0 / 0; veri sağlığı iki sütun ve **0 / 0** (boş değil); grafik ve
tablolar "No results found.". `login_investigation`: özet 0 / 0 / 0 / 0, olay
tablosu boş, yeni açıklama metni görünüyor.

Bu Splunk'ta `index=*` içinde (eğitim index'i hariç) son 30 günde 4624/4625 olayı
yok; olay içeren tek index `soc_login_lab` (4170). **Gerçek Windows log testi
yapılamadı; geçti sayılmaz.**

### Diğer

- Konsoldaki 404/500 hataları Splunk'ın kendi isteklerinden: `config?autoload=1`,
  `structured_data_service`, KV store `RecentlyViewedKO` / `Favorites`,
  `util/log/js`. `dashboard.js` ve `dashboard.css` Splunk'ın boş yer tutucularıdır
  (200, "fallback"); pakette JS/CSS yok.
- Aynı paket üzerinde (SHA256 değişmedi) 3 birim test ve yerel AppInspect 4.4.1
  yeniden çalıştırıldı: 88 success, 3 warning, 1 skipped, 0 failure, 0 error.
- Bu turda uygulamada hata bulunmadı; yeni paket üretilmedi.
- Paketteki README.txt (satır 11–14) ve CHANGELOG hâlâ "0.4.1 canlı doğrulama
  bekliyor" diyor. Doğrulama yapıldı; bu metin bir sonraki pakette güncellenecek.
  Yalnızca bunun için yeniden yükleme istenmedi.

### Açık kalanlar

- Gerçek Windows Security logu (bu Splunk'ta yok; log kaynağı kararı bekliyor).
- Linux veya AppInspect API ile ARM64 ve symlink kontrolleri (Windows'ta çalışmıyor).
- Excel'de CSV açma, büyük veri performansı, çok kullanıcılı yetkilendirme.

## 10 Aralık 2026 — 0.4.2 (yerleşim) kurulum ve canlı test

Kurulum: `dist/soc_login_review-0.4.2.tar.gz` (SHA256 `eb587bb5…65ffdd6b`), oturum açık
Splunk sayfasından REST `apps/local` (`update=true`) ile yüklendi; kullanıcı müdahalesi
gerekmedi. REST: sürüm 0.4.2, etkin. Kurulu dört ekranın XML'i üretilen dosyalarla aynı
(satır sonları eşitlendikten sonra SHA-256). Önce/sonra görüntüleri için 0.4.1 birkaç
dakikalığına aynı yolla geri kuruldu, ölçüldü ve 0.4.2 yeniden kuruldu.

Ortam: Splunk Enterprise 10.6.2.5 (Windows), uygulama içi tarayıcı; görünüm 1440×900,
1024×800, 820×900 ve 700×900. Sayılar panellerin arama işlerinden, yerleşim DOM
ölçümünden okundu. Tarayıcı paneli gizliyken sayfa arka planda çizildiği için ölçümler
ekran görüntüsü alındıktan sonra yapıldı.

### Değişmeyen sonuçlar (0.4.1 tablosuyla karşılaştırma)

| Durum | 0.4.2 | Beklenen |
|---|---|---|
| Varsayılanlar | 4,170 / 3,620 / 550; sağlık 7 / 8 / 0; bulgular 5 / 8 / 8; grafik 153 saat, 90'ı 0, toplam 4170 | Aynı |
| Hesap lab_deniz | 11 / 1 / 10; 0 / 0 / 0; 1 / 1 / yok; 1 saat | Aynı |
| IP 203.0.113.100 | 70 / 0 / 70; yok / yok / 7; 145 saat, 138'i 0 | Aynı |
| lab_user_0* (alana yazıp Submit, gerçek tıklama) | 1,153 / 1,068 / 85; yok / yok / 7; 152 saat, 96'sı 0 | Aynı |
| lab_target + 198.51.100.100 | 214 / 4 / 210; 4 / 7 / yok | Aynı |
| IP bilinmiyor | 8 / 0 / 8; sağlık 0 / 8 / 0 | Aynı |
| Olmayan hesap | 0 / 0 / 0; sağlık 0 / 0 / 0; grafik satırı yok | Boş hücre yok, sahte sıfır çizgisi yok |
| 9–10 Aralık | 1,185 / 1,033 / 152; 2 / 2 / 0; 1 / 2 / 2; 33 saat, 15'i 0 | Aynı |
| 9 Aralık | 593 / 517 / 76; 1 / 1 / 0; 1 / 1 / 1; 9 saat | Aynı |
| Eşikler: hata 10 / hata 50 / hesap 10 / hesap 20 | 5/8/8; yok/yok/8; 5/8/7; 5/8/yok | Aynı |
| Parametresiz adres | Arama başlamadı (Submit bekliyor) | `autoRun=false` |

Filtre ve eşik satırlarının çoğu, form token'ları sayfa içinden ayarlanarak çalıştırıldı;
yalnızca lab_user_0* satırı arayüzden yazılıp Submit'e basılarak denendi.

Çok hesap tablosunda "Denenen hesaplar" artık tek metin (`lab_user_01, …, lab_user_10`).
Farklı hesap sayısı 10 ve satır sayısı 8, değişmedi.

### Kanıt bağlantıları (gerçek tıklama, 0.4.2)

| Tıklanan tablo · hücre | Kanıt ekranına gelen | Sonuç |
|---|---|---|
| Önce bakın · lab_deniz, Hesap | lab_deniz + 198.51.100.20, All time | 11 / 1 / 10 / 1; 11 olay |
| 5 dk yoğun · lab_target satırı, Kaynak IP | lab_target + 198.51.100.100 | 214 / 4 / 210 / 1 |
| 5 dk çok hesap · 203.0.113.30 | * + 203.0.113.30 | 3 / 0 / 3 / 1 |
| Kaynak IP listesi · 198.51.100.100 | * + 198.51.100.100 | 214 / 4 / 210 / 1 |
| Hesap listesi · lab_deniz | lab_deniz + * | 11 / 1 / 10 / 1 |
| En yeni 100 olay · 203.0.113.210 | lab_order_test + 203.0.113.210 | 14 / 7 / 7 / 1 |
| Önce bakın, 9 Aralık filtreli · 198.51.100.100 | lab_target + 198.51.100.100; 1796763600–1796850000, seçici "Dec 9, 2026" | 31 / 1 / 30 / 1 |

Kanıt ekranında hesap * ve IP 203.0.113.100 yazıldı. Submit'e basmadan sonuç değişmedi
(14 / 7 / 7 / 1); Submit'ten sonra 70 / 0 / 70 / 1 geldi.

### CSV

- Olay panelinden Export → `kanit_0_4_2_lab_order_test` → Export tıklandı. İstek 200
  döndü ve tarayıcıya indirme olarak devredildi (`ERR_ABORTED`, 0.4.1'deki gibi).
- **Dosya 13 dakika içinde İndirilenler klasöründe görünmedi; diske inme bu turda geçti
  sayılmıyor.** Bu sırada Claude oturumu hiçbir pencerede açık değildi; tarayıcı paneli
  gizliydi. Nedeni doğrulanmadı.
- Aynı dışa aktarma adresi sayfa içinden okundu: 2.902 bayt (0.4.1'de diske inen dosyayla
  aynı boyut), BOM'suz UTF-8, CRLF, başlık Zaman, Cihaz, Hesap, Kaynak IP, Sonuç, Olay
  kodu, Giriş türü, Hata nedeni, Ham kayıt; 14 satır (7 × 4624, 7 × 4625).
- 0.4.2 bu aramaları değiştirmediği için içerik 0.4.1 ile aynı.

### Yerleşim ölçümleri

| Ekran | 0.4.1 | 0.4.2 |
|---|---|---|
| Genel bakış 1440 px | 4206 px yükseklik; başlık 90, filtreler 134, sayaçlar 234 px; 5 dk satırı 1738 px | 2722 px; 60 / 70 / 170 px; 5 dk tabloları 317 ve 479 px |
| Genel bakış 1024 px | Ölçülmedi | Taşma yok; sayaçlar 2×2; iç kaydırma yok |
| Genel bakış 820 px | Sayfa 960 px (155 px yatay taşma); 5093 px; 3 tablo iç kaydırmalı | Taşma yok; 3870 px; iç kaydırma yok |
| Genel bakış 700 px | Ölçülmedi | Taşma yok; paneller alt alta, filtreler ikişerli |
| Kanıt ekranı 820 px | Sayfa 960 px; olay tablosu 1018/784 px; 2325 px | Taşma yok; olay tablosu 720/637 px (83 px iç kaydırma); 1894 px |
| Gerçek veri ekranları 820 px | — | Taşma yok; 11 + 2 arama hatasız, 0 / 0 / 0, sağlık 0 / 0 |

Stil bloğu canlı sayfada boşaltıldığında (simülasyon) ekran Splunk'ın varsayılan
düzenine döndü: 960 px, panel ve Submit çalışıyor. Yönetici ayarıyla stilin kaldırılması
denenmedi.

### Paket ve denetimler

- `check_and_package.py` geçti. Yeni kontrollerin denetledikleri:
  - her ekranda tek stil bloğu, script yok;
  - stilde `<`, `>`, `&`, `url(` ve `@import` yok;
  - sayaç ve grafik yüksekliği.
- 3 birim test geçti.
- Yerel AppInspect 4.4.1: 88 success, 3 warning, 1 skipped, 0 failure, 0 error; uyarılar
  0.4.1 ile aynı (docs/APPINSPECT-0.4.2.md).
- Konsoldaki 404'ler 0.4.1'deki gibi Splunk'ın kendi isteklerinden.

### Açık kalanlar

- Gerçek Windows Security logu (bu Splunk'ta yok). **Geçti sayılmaz.**
- Linux veya AppInspect API ile ARM64 ve symlink kontrolleri. **Yapılmadı.**
- 0.4.2'de CSV'nin diske inmesi (yukarıda). Excel'de açma, büyük veri, çok kullanıcı.
