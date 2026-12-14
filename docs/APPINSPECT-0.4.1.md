# Yerel AppInspect — 0.4.1, 9 Aralık 2026

Resmî splunk-appinspect 4.4.1, Windows üzerinde `dist/soc_login_review-0.4.1.tar.gz`
paketine `work/run_appinspect.ps1` ile (test modu) çalıştırıldı.
Sonuç: 88 success, 162 not_applicable, 3 warning, 1 skipped; 0 failure, 0 error,
0 future_failure (254 kontrol). Rapor: `dist/appinspect-local.json`, çıktı: `dist/appinspect-run.log`.
Trusted libraries listesi bu koşuda güncel bulundu.

Uyarılar 0.4.0 ile aynı:
- `check_aarch64_compatibility`: Windows'ta çalışmıyor; Linux veya AppInspect API gerekli.
- `check_symlink_outside_app`: Windows'ta çalışmıyor; Linux/API gerekli.
- `check_hostnames_and_ips`: README.txt satır 12'deki Splunk sürümü 10.6.2.5 özel IP sanıldı.
  Uygulama bu adrese bağlanmıyor. Ara bir koşuda CHANGELOG.txt'ye eklenen aynı sürüm
  numarası da bu uyarıya girdi; CHANGELOG satırı "10.6" olarak sadeleştirildi.

Atlanan: `check_for_valid_package_id` (app.manifest yok).

10 Aralık'ta aynı paket (SHA256 `91332fd6…875cd90c`, kurulu olanla aynı) üzerinde
yeniden çalıştırıldı; sonuç değişmedi: 88 success, 162 not_applicable, 3 warning,
1 skipped, 0 failure, 0 error.

0.4.0 raporu korunarak `dist/appinspect-0.4.0-local.json` ve `dist/appinspect-0.4.0-run.log`
adlarıyla saklandı. Linux/API doğrulaması, Splunkbase başvurusu ve yayın yapılmadı.
Lisans kararı kullanıcıda.
