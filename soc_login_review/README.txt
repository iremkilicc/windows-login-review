Windows Login Review 0.4.3
==========================

PURPOSE
A read-only Splunk application for investigating Windows authentication events
4624 and 4625. Findings are investigation candidates, not proof of compromise.
No executable runtime code, data inputs, scheduled searches, external requests,
credentials, custom roles, or automated response actions are installed.

COMPATIBILITY AND REQUIREMENTS
Target: Splunk Enterprise. Version 0.4.1 was installed and exercised on Windows
with Splunk Enterprise 10.6.2, patch 5, using synthetic training events only.
Version 0.4.2 changes the layout only and was exercised the same way. Version
0.4.3 updates the support link and package metadata only. Real Windows Security
data has not been tested. Splunk Cloud compatibility has not been established.
Do not advertise untested versions or Cloud approval.
Users need an existing Splunk role with access to their chosen index. The app
does not grant index access. Windows events must already be ingested and have
correct event timestamps and fields. The app does not collect or repair logs.

INSTALL / UPGRADE
Apps > Manage Apps > Install App From File. Choose the app tar.gz. For an upgrade,
select Upgrade app. Restart only if Splunk requests it, then refresh the browser.
No dependencies or external packages are required in the Splunk runtime.
Upgrade note: the main view now uses indexed Windows data; synthetic CSV users
must switch to the Training view. User changes belong in local/, not default/.

CONFIGURATION AND USAGE
1. Open Windows Giris Inceleme (main/native view).
2. Enter one index name, select a bounded time range, and click Submit.
   The default windows_security is an example, not an auto-created index.
3. Optional account/IP filters accept * for all values. Pick thresholds from
   the dropdown lists. A view opened without form values in its address waits
   for Submit. An address that already carries form values, such as an evidence
   link or a bookmarked result, runs its searches immediately (Splunk behavior).
4. Click a source IP, account or event row to open an evidence view. The source
   time range is retained and the selected context loads immediately. Click
   Submit there only after changing a filter.
5. Review success/failure labels, logon type, target device and raw records.
   The evidence view may include multiple devices for a selected account/IP;
   compare the device field. Only the newest 200 events are displayed, in time
   order. Use the panel Export control for a CSV evidence table.
6. Main tables are limited to 100 rows; this is a display limit, not a statement
   that only 100 matching patterns exist. The evidence summary counts all matches.
7. Column headers are readable display labels (currently Turkish). Linked tables
   keep the technical account and src_ip fields hidden in the results so the
   evidence links work; a CSV export can therefore contain both forms. Displayed
   times use the YYYY-MM-DD HH:MM:SS format in the user's Splunk time zone.
8. The hourly chart covers the hours between the first and last matching event.
   Hours without matching events are drawn as 0. A zero can also mean that logs
   were not collected for that hour; check ingestion before drawing conclusions.
9. Layout: each view carries a small style block inside an HTML panel (spacing,
   text size, narrow-screen wrapping). There is no JavaScript. If Splunk is
   configured to remove style blocks from dashboard HTML, the views keep working
   with Splunk's default layout.
10. CSV exports are UTF-8 without a byte order mark. To open one in Excel, use
   Data > From Text/CSV and choose UTF-8.

SUPPORTED FIELD MAPPINGS
EventCode / EventID; TargetUserName / Target_User_Name;
IpAddress / Source_Network_Address; LogonType / Logon_Type.
Device uses extracted_host when present, otherwise Splunk host metadata.
Account_Name is deliberately not chosen automatically: it can be multivalued
or refer to the wrong account. Verify mappings with raw data in your environment.
No claim is made that every Windows TA configuration is supported.

TRAINING MODE
The Training view is only for the supplied synthetic CSV in the external project
repository. The CSV is not automatically indexed and is not bundled in this app.
Use a dedicated soc_login_lab index and load the CSV once. Training reparses its
UTC timestamp field at search time because old ingestions may have incorrect
_time values. To avoid excluding such events, only Training searches dispatch
from epoch to +10y, then apply the selected range after parsing. This is unsuitable
for a large production index. Invalid timestamps are counted as a data health
issue and excluded from time-based detections. Native mode never rewrites _time.

DETECTION SEMANTICS / LIMITS
- Burst and multi-account searches use fixed five-minute buckets. Boundary
  splitting and low-rate/distributed activity can evade those thresholds.
- Success-after-failures counts matching device/account/IP failures in the prior
  ten minutes. Other successes may occur between them. It does not assert an
  uninterrupted password-guessing sequence. Same-second ordering is ambiguous;
  candidates whose last failure shares the success timestamp are excluded.
- Missing account/IP is excluded from pattern tables, retained in health counts.
- A selected range can truncate precursor events. Expand the range when reviewing.
- Logon type descriptions are context, not proof of interactive human activity.
- Account spray counts accounts, not passwords: the same-password hypothesis is
  not established from these events alone.
- Sort and streamstats require capacity planning. Streamstats platform limits may
  drop state for high-volume data. No production throughput claim is made.
- Known benign explanations include typing mistakes, stale service credentials,
  scanners, and authorized tests. Investigate before deciding or escalating.

TROUBLESHOOTING
No events: verify index permissions, time range, ingestion and EventCode/EventID.
Blank fields: compare the field mapping above to raw events. Do not guess values.
Training totals differ: check duplicate CSV uploads and date selection.
Time errors: use Native only after ingest timestamp configuration is correct;
Training is an explicit example-data workaround, not a production repair.
Search limits/warnings: narrow the time range and inspect the Splunk job messages.
Upgrade seems unchanged: hard refresh; check for user overrides in local/.

SUPPORT AND RELEASE STATUS
Publisher: iremkilicc. Support and issue tracker:
https://github.com/iremkilicc/windows-login-review/issues
This is a community project with no SLA. Publisher identity was provided by
the owner. Open an issue for bug reports and questions.
No submission or approval is claimed. See the project release checklist.

LICENSE
MIT License. See LICENSE for the terms. No Splunk trademarks or third-party icons are bundled.

