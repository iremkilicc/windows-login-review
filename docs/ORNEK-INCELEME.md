# Örnek SOC incelemesi: hatalı girişlerden sonra başarı

## Kapsam

Tamamen kurgusal eğitim verisi; gerçek bir kuruluş olayı değildir. Giriş İnceleme 0.2.2 uygulamasının sonuçları kullanıldı. Sonuçlar saldırganı veya hesabın ele geçirildiğini kanıtlamaz.

## Bulgular

7 Aralık 2026, Türkiye saati 12:10–12:12 arasında LAB-WIN01 cihazındaki lab_deniz hesabı için 198.51.100.20 kaynağından 10 başarısız giriş ve ardından bir başarılı giriş görüldü. İlk hatadan başarıya 120 saniye geçti.

LAB-SRV02 üzerindeki lab_target hesabına 198.51.100.100 kaynağından 7–13 Aralık arasında günlük 30 başarısız deneme görüldü. 7, 9, 11 ve 13 Aralıkta 100 saniye içinde başarı geldi. Ayrıca 203.0.113.100 kaynağı aynı beş dakikalık dilimde 10 farklı hesap için hata üretti.

## Analist yorumu

Tek hesapta yoğun hatayı izleyen başarı öncelikli inceleme gerektirir. Çoklu hesap örüntüsü parola denemeleriyle uyumlu olabilir. Bununla birlikte parolasını yanlış giren kullanıcı, eski kimlik bilgisi kullanan uygulama veya yetkili test gibi açıklamalar dışlanmadan olay doğrulanmış sayılamaz.

## Gerçek bir olayda sonraki adımlar

1. Ham 4624/4625 olaylarındaki cihaz, hesap, LogonType, hata kodları ve varsa oturum kimliğini doğrula.
2. Kaynağın beklenen bir cihaz/servis olup olmadığını ve hesap sahibinin etkinliğini kontrol et.
3. Başarıdan sonra yeni süreç, PowerShell, uzak bağlantı veya ayrıcalık etkinliği bulunup bulunmadığını ilgili loglarla incele.
4. Bulguları zaman çizelgesiyle kaydet; kurumun prosedürüne göre üst analiste aktar. Otomatik engelleme kararını yalnızca bu tablodan verme.

## Veri kalitesi

İndekslenmiş zaman bazı ileri tarihli örneklerde hatalıydı. Uygulama eğitim modunda timestamp alanını UTC olarak ayrıştırıp zaman filtresini buna uygular. Kalıcı kayıtlar düzeltilmiş değildir. Gerçek dağıtımda ingest ayarı ayrıca düzeltilmelidir.
