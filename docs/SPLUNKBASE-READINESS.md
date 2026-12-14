# Splunkbase submission candidate — 0.3.0

> Historical checklist. The current package is 0.4.2. The publisher approved the
> MIT License on 14 December 2026; the packaged app license and listing draft
> have been updated. Remaining release gates below must be rechecked for 0.4.2.

This is a preparation checklist, not an approval claim.

## Completed locally

- Package identity matches the root directory: soc_login_review.
- Launcher/id version fields agree; candidate version 0.3.0.
- Single-root tar.gz; normalized 0644 file modes, no local overrides, virtual
  environments, CSV datasets, runtime Python, credentials or third-party logos.
- Original PNG app icons (36/72 px).
- English packaged README, installation/configuration/troubleshooting/limits.
- Native searches use selected dispatch range; Training is explicitly separate.
- Read-only evidence views; account/IP/time drilldowns URL-escape row values.
- String tokens use SPL string escaping; thresholds use fixed dropdown choices
  and numeric conversion. No raw user-provided SPL is evaluated as a command.
- No external services, data collection, new roles or scheduled actions.

## Release gates still open

1. Official AppInspect CLI report must be inspected. No local XML check replaces it.
2. Run 0.3.0 dashboards in Splunk. Test every panel, links, empty results, account,
   IP and combined filters, threshold changes and a bounded time range.
3. Validate real Windows log ingestion and mappings (native and XML Windows fields).
   Local Windows Security query returned no matching 4624/4625 events on 8 Dec 2026;
   do not change audit policy or claim production compatibility to fill this gap.
4. Publisher iremkilicc and GitHub support profile were confirmed. MIT License
   is now included in the 0.4.2 package. Confirm the public repository URL before
   listing; the profile is currently the support contact.
5. Confirm unique public app name/id availability during listing creation.
6. Create actual candidate screenshots after runtime tests (listing guidance
   currently specifies 623x350 PNG). Do not fabricate screenshots or reuse 0.2.x
   screenshots as evidence of 0.3.0 functionality.
7. Declare only tested Splunk versions. Cloud validation is separate and pending.
8. Owner reviews listing claims and signs required developer/distribution terms
   during submission. No account creation, agreement acceptance, upload or public
   submission has been performed by this task.

## Suggested manual test sequence

Training overview, soc_login_lab, All time, filters *:
4170 total / 3620 success / 550 failure; missing account 7 / IP 8; bad timestamp 0.
Default thresholds: eight burst groups and eight multi-account buckets; five
success-after-failure candidates matching data/expected_sequences.json.
Click lab_deniz -> evidence view, click Submit -> 11 / 1 / 10; timestamps 12:10 to
12:12 on 7 Dec in Europe/Istanbul. IP-only link should show the same fixture set.
Combined account lab_deniz / IP 198.51.100.20 -> 11 / 1 / 10.
Nonexistent account -> 0 / 0 / 0; no misleading attack verdict.
Set failure threshold 20 -> lab_deniz no longer appears in burst/success tables.
Set account threshold 20 -> no fixture multi-account candidates.
Training custom range 9 Dec 2026 00:00 to 10 Dec 00:00 Europe/Istanbul:
593 total / 517 success / 76 failure. Reset to All time after testing.
Native: narrow dispatch confirmed in job inspector; does not rewrite _time.
Evidence tables limit newest 200; overview tables limit 100; summaries count all.

## References checked

https://dev.splunk.com/enterprise/docs/releaseapps/splunkbase/approvalcriteria/
https://dev.splunk.com/enterprise/docs/planapps/cloudready/
https://dev.splunk.com/enterprise/docs/releaseapps/splunkbase/app-tiering/
https://dev.splunk.com/enterprise/docs/releaseapps/splunkbase/submit-splunkbase-apps/configure-app-information/

Reference date: 8 December 2026. Requirements may change before submission.

