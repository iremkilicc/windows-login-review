# Splunkbase readiness — 0.4.3 candidate

Status: submission-ready candidate; not submitted or approved. Checked 15 December 2026.

## Ready for the next submission step

- Public source repository: https://github.com/iremkilicc/windows-login-review
- Candidate package: `dist/soc_login_review-0.4.3.tar.gz`
- App folder and `[package] id` match: `soc_login_review`.
- Package app version: `0.4.3`.
- MIT license is included in the repository and packaged app.
- Root README explains purpose, installation, supported scope, project files, and known limits.
- Runtime exercise on Splunk Enterprise 10.6.2, patch 5 used synthetic training data. Version 0.4.2 was checked at multiple viewport widths; see `TEST-RAPORU.md`.
- Local Splunk AppInspect CLI 4.4.1 report for the exact 0.4.3 archive: 89 success, 162 not applicable, 2 warnings, 1 skipped, 0 failures, 0 errors, 0 future failures. See `APPINSPECT-0.4.3.md`.
- The CLI could not download updated trusted-library metadata, so this run may differ from current AppInspect API checks.
- CSV export to a locally saved file was verified for 0.4.1 (see `TEST-RAPORU.md`); 0.4.3 has not been reinstalled and retested in Splunk yet.

## Must be stated accurately in the listing

- Product compatibility: Splunk Enterprise 10.6.2, patch 5 was exercised. Do not claim broader tested versions without evidence.
- Splunk Cloud compatibility: not established. The local CLI report is not the current AppInspect API result or Splunk Cloud vetting result.
- Real Windows event data: not tested; validation used synthetic records.
- The app is read-only and provides investigation candidates, not confirmed attack verdicts.
- The app does not collect logs, repair timestamps, call external services, or take response actions.
- Support: community project; use the repository issue tracker. Do not promise an SLA.

## Final actions on the Splunkbase form

1. Upload `dist/soc_login_review-0.4.3.tar.gz` and request the current AppInspect API/cloud-tag result. The local CLI is a preliminary check and has fewer checks than the API.
2. Review any API warnings, failures, and skipped checks; fix or explain them before submitting.
3. Confirm app name availability and paste the prepared fields from `SPLUNKBASE-LISTING-DRAFT.md`.
4. Add genuine product screenshots if desired. If uploaded, use PNG images at 623 × 350 pixels; do not fabricate UI evidence.
5. Sign in to the publisher's Splunkbase account, accept required publisher/distribution terms, and submit only after reviewing the package version and public download choice.

## Submission choices to use unless the owner changes them

- Publisher: `iremkilicc` (community; not Splunk-built, Cisco-built, or partner-supported).
- Hosting: Splunkbase hosted; public download.
- Content type: App.
- License: MIT.
- Source repository and support: https://github.com/iremkilicc/windows-login-review
- Do not claim Splunk Cloud compatibility until Splunk's checks confirm it.

Splunkbase manually reviews a new listing and automatically runs validation. Approval, Cloud compatibility, and publication are Splunk decisions; none is guaranteed by the local report. References: [Splunkbase submission](https://dev.splunk.com/enterprise/docs/releaseapps/splunkbase/), [AppInspect](https://dev.splunk.com/enterprise/docs/developapps/testvalidate/appinspect/), [file standards](https://dev.splunk.com/enterprise/docs/releaseapps/splunkbase/approvalcriteria/).
