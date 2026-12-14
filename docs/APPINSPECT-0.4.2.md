# Yerel AppInspect — 0.4.2, 10 Aralık 2026

Resmî splunk-appinspect 4.4.1, Windows üzerinde `dist/soc_login_review-0.4.2.tar.gz`
paketine (SHA256 `eb587bb5…65ffdd6b`) `work/run_appinspect.ps1` ile (test modu) çalıştırıldı.
Sonuç: 88 success, 162 not_applicable, 3 warning, 1 skipped; 0 failure, 0 error,
0 future_failure (254 kontrol). Rapor: `dist/appinspect-local.json`, çıktı:
`dist/appinspect-run.log`. Trusted libraries listesi güncel bulundu.

Uyarı ve atlanan kontroller 0.4.1 ile birebir aynı (iki rapor betikle karşılaştırıldı):
- `check_aarch64_compatibility`: Windows'ta çalışmıyor; Linux veya AppInspect API gerekli.
- `check_symlink_outside_app`: Windows'ta çalışmıyor; Linux/API gerekli.
- `check_hostnames_and_ips`: README.txt satır 12'deki Splunk sürümü 10.6.2.5 özel IP
  sanıldı. Uygulama bu adrese bağlanmıyor.
- Atlanan: `check_for_valid_package_id` (app.manifest yok).

0.4.2'deki yeni stil bloğuyla ilgili: `check_html_dashboards` ve diğer pano XML
kontrolleri başarılı. AppInspect 4.4.1'de Simple XML HTML panelindeki `<style>` için
ayrı bir kontrol görünmüyor; bu, Splunk Cloud incelemesinin aynı sonucu vereceği
anlamına gelmez.

0.4.1 raporu `dist/appinspect-0.4.1-local.json` ve `dist/appinspect-0.4.1-run.log`,
0.4.1 sağlama toplamları `dist/SHA256SUMS-0.4.1.txt` adıyla saklandı. Linux/API
doğrulaması, Splunkbase başvurusu ve yayın yapılmadı. Lisans kararı kullanıcıda.
