# Yerel AppInspect — 0.4.0, 9 Aralık 2026

Resmî splunk-appinspect 4.4.1, Windows üzerinde `dist/soc_login_review-0.4.0.tar.gz`
paketine `work/run_appinspect.ps1` ile (test modu) çalıştırıldı.
Sonuç: 88 success, 162 not_applicable, 3 warning, 1 skipped; 0 failure, 0 error,
0 future_failure (254 kontrol). Rapor: `dist/appinspect-local.json`, çıktı: `dist/appinspect-run.log`.
Bu koşuda trusted libraries güncellemesi çevrimiçi indirildi.

Uyarılar 0.3.1 ile aynı:
- `check_aarch64_compatibility`: Windows'ta çalışmıyor; Linux veya AppInspect API gerekli.
- `check_symlink_outside_app`: Windows'ta çalışmıyor; Linux/API gerekli.
- `check_hostnames_and_ips`: README.txt satır 12'deki Splunk sürümü 10.6.2.5 özel IP sanıldı.
  Uygulama bu adrese bağlanmıyor.

Atlanan: `check_for_valid_package_id` (app.manifest yok).

Betik düzeltmesi: `run_appinspect.ps1` içindeki ASCII yol kontrolü Türkçe sistem ayarında
"HUAWEI" içindeki `I` harfini büyük/küçük harf duyarsız eşleşmede `ı` saydığı için geçerli
geçici yolu reddediyordu. Kontrol `-cmatch` (duyarlı) yapıldı; libmagic yöntemi değişmedi.

0.3.1 raporu korunarak `dist/appinspect-0.3.1-local.json` ve `dist/appinspect-0.3.1-run.log`
adlarıyla saklandı. Linux/API doğrulaması, Splunkbase başvurusu ve yayın yapılmadı.
Lisans kararı kullanıcıda.
