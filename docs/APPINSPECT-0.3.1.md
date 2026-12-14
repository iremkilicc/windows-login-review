# Yerel AppInspect — 9 Aralık 2026

Resmî splunk-appinspect 4.4.1, Windows üzerinde 0.3.1 paketine çalıştırıldı.
Sonuç: 88 success, 162 not_applicable, 3 warning, 1 skipped; 0 failure,
0 error, 0 future_failure (254 kontrol). Rapor: dist/appinspect-local.json.

Kontroller kapatılmadı. Unicode dizinde libmagic açılamadığı için kurulu magic
paketinin değiştirilmemiş kopyası ASCII geçici dizinden yüklendi.
Trusted libraries güncellemesi ağ hatası nedeniyle son koşuda atlandı;
bu nedenle çevrimiçi son doğrulamanın yerine geçmez.

Uyarılar:
- ARM64 kontrolü Windows'ta çalışmıyor; Linux veya AppInspect API gerekli.
- Paket dışı symlink kontrolü Windows'ta çalışmıyor; Linux/API gerekli.
- README.txt içindeki Splunk sürümü 10.6.2.5 özel IP sanıldı. Bu bir
  sürüm uyumluluğu notudur; uygulama bu adrese bağlanmıyor.

Atlanan kontrol: app.manifest yokken geçerli paket kimliği manifest kontrolü.

0.3.0 ilk raporundaki is_configured=1 düzeltildi: yeni kurulum için 0.
check_for_updates=false eklendi; yönetici yazma yetkisine sc_admin eklendi.
Bu son değişiklikler Splunk Cloud uyumluluğu kanıtı değildir.

Tekrar çalıştırma: work/run_appinspect.ps1 (çevrimiçi) veya açıkça
work/run_appinspect.ps1 -Offline. Linux GitHub iş akışı henüz çalıştırılmadı.
Canlı kullanıcı ekranları 0.3.0 içindir; 0.3.1 canlı testi bekliyor.
Splunkbase başvurusu ve yayın yapılmadı. Lisans kararı kullanıcıda.
