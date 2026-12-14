# Local AppInspect — 0.4.3 candidate

Date: 14 December 2026. Official `splunk-appinspect` CLI 4.4.1, Windows,
`--mode precert`, exact package `dist/soc_login_review-0.4.3.tar.gz`.

| Result | Count |
|---|---:|
| Success | 89 |
| Not applicable | 162 |
| Warning | 2 |
| Skipped | 1 |
| Failure / error / future failure | 0 |

Warnings are environment-limited checks: AArch64 binary compatibility and
symlink-outside-app checks ask to run AppInspect on another OS or use the API.
The skipped `check_for_valid_package_id` says no `app.manifest` was found; the
app does declare `soc_login_review` in `default/app.conf` under `[package] id`.

The CLI attempted to update trusted-library metadata but could not download it.
Therefore this is a clean local preliminary result, not a claim that the latest
trusted rules or Splunkbase's online validation passed. Request an AppInspect
API result for this exact archive before submission. Splunk account credentials
were not used by this local check.

Package SHA-256: `3347fad38902e62d1da1a59d0580c5850a7b47d236f77e9b0abc4bbb2d5ef70a`.
The checksum is also recorded in `dist/SHA256SUMS.txt`. The raw local report
and run log are in `dist/appinspect-0.4.3-current-local.json` and
`dist/appinspect-0.4.3-current-local.log` respectively.
