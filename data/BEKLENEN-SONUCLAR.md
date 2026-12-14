# Eğitim verisi — beklenen sonuçlar

Veri tamamen kurgusaldır. Adresler dokümantasyon için ayrılmış örnek IP aralıklarındandır. Saldırı gerçekleştirilmez.

Ana dosya artık **4.170 olay** içerir. 4624: **3.620**, 4625: **550**.

7–13 Aralık 2026 UTC zaman aralığına yayılır; bazıları bugüne göre ileri tarihlidir. Splunk'ta **All time** seçin. 30 düzenli eğitim hesabı ve ek senaryo hesapları, 8 istemci ve 2 sunucu etiketi bulunur. Ham alanların cihaz kimliklerini modellemesi eğitim amaçlıdır; gerçek EVTX değildir.

Eklenen senaryolar: 3.500 normal başarılı giriş, 105 yazım hatası ve ardından başarı, 84 hizmet hesabı hatası, 210 yoğun başarısız deneme, bunlardan sonra 4 başarı, 70 çoklu hesap denemesi, 42 dağıtık deneme. Toplam 8 kayıtta kaynak IP, 7 kayıtta hedef hesap eksiktir. Ayrıca başarı olayının başarısızlıktan **önce** geldiği 7 çift vardır; zaman sıralaması sorgusunun yanlış eşleştirme üretmediğini kontrol etmek içindir.

Kesin makine okunabilir toplamlar: `expected_counts.json`.

Orijinal **22 olaylık** küçük dosya `synthetic_windows_logons_small.csv` olarak korundu (4 başarılı, 18 başarısız). Aşağıdaki tablo bu küçük dosyayı anlatır:

| Senaryo | Kayıtlar | Beklenen yorum |
|---|---|---|
| normal_typo | 2 başarısız, ardından 1 başarılı | Kullanıcı hatası olasılığını da araştır |
| concentrated_failures | Aynı hesap ve IP için 10 başarısız, ardından 1 başarılı | Öncelikli inceleme; tek başına ihlal kanıtı değil |
| multiple_accounts | Aynı IP'den üç farklı hesaba birer başarısız | Birden fazla hesap hedefi; gerçek password spraying olduğunu bu veri kanıtlamaz |
| service_failures | 2 başarısız, Logon Type 5 | Hizmet kimlik bilgisi sorunu dahil alternatifleri değerlendir |
| ordinary_success | 2 başarılı giriş | Başarılı giriş tek başına şüpheli değil |
| missing_source | Kaynak IP'si boş 1 başarısız | Kaynağı tahmin etme; alan eksikliğini belirt |

Zaman: 7 Aralık 2026, UTC. Senaryo etiketi eğitim cevabıdır; gerçek tespit sorguları `scenario` alanını kullanmamalı.

Test: bağımsız olarak toplamları ve hesap/IP dağılımlarını bul. Daha sonra uygulama sonuçlarıyla karşılaştır.
