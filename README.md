# Windows Login Review for Splunk

Windows Login Review is a focused, read-only Splunk app for investigating Windows Security authentication events **4624** (successful logon) and **4625** (failed logon). It groups activity into review candidates and lets an analyst drill from a summary to the underlying records.

This project is an independent community app. It is not affiliated with or endorsed by Splunk.

## What it does

- Summarizes successful and failed logons and basic data health.
- Highlights bursts of failed logons, activity across multiple accounts, and successful logons following failures.
- Provides account, source IP, time-range, and evidence drilldowns.
- Includes a separate training view backed by synthetic Windows log data.
- Makes no data collection, scheduled searches, external requests, or automated response changes.

Findings are investigation leads. They do not by themselves prove compromise. The app requires Windows events to already be indexed in Splunk and does not configure data collection or repair timestamps.

## Install

In Splunk Enterprise, open **Apps → Manage Apps → Install app from file** and choose `dist/soc_login_review-0.4.3.tar.gz`. The main view uses data already indexed in your Splunk environment. For the included synthetic lab, open the training view and follow `data/BEKLENEN-SONUCLAR.md`.

The app has been exercised with synthetic training events on Splunk Enterprise 10.6.2, patch 5. Real Windows log mappings and Splunk Cloud compatibility have not been established. See `soc_login_review/README.txt` for configuration, field mapping, troubleshooting, and limits.

## Project files

- `soc_login_review/` — app source
- `dist/soc_login_review-0.4.3.tar.gz` — installable app package
- `data/` — synthetic training records and expected results
- `searches/` — SPL searches used by the app
- `docs/` — test notes, example investigation, design notes, and release checklist
- `work/` — scripts used to build and inspect the package

## License

MIT. See `LICENSE` and `soc_login_review/LICENSE`.
