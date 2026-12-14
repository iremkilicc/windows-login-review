# Splunkbase readiness — 0.4.2

Status: candidate prepared; not submitted or approved. Checked 14 December 2026.

## Ready for the next submission step

- Public source repository: https://github.com/iremkilicc/windows-login-review
- Candidate package: `dist/soc_login_review-0.4.2.tar.gz`
- App folder and `[package] id` match: `soc_login_review`.
- Package app version: `0.4.2`.
- MIT license is included in the repository and packaged app.
- Root README explains purpose, installation, supported scope, project files, and known limits.
- Runtime exercise on Splunk Enterprise 10.6.2.5 used synthetic training data. Version 0.4.2 was checked at multiple viewport widths; see `TEST-RAPORU.md`.
- Local Splunk AppInspect CLI 4.4.1 report for 0.4.2: 88 success, 162 not applicable, 3 warnings, 1 skipped, 0 failures, 0 errors, 0 future failures. See `APPINSPECT-0.4.2.md`.

## Must be stated accurately in the listing

- Product compatibility: Splunk Enterprise 10.6.2.5 was exercised. Do not claim broader tested versions without evidence.
- Splunk Cloud compatibility: not established. The local CLI report is not the current AppInspect API result or Splunk Cloud vetting result.
- Real Windows event data: not tested; validation used synthetic records.
- The app is read-only and provides investigation candidates, not confirmed attack verdicts.
- The app does not collect logs, repair timestamps, call external services, or take response actions.
- Support: community project; use the repository issue tracker. Do not promise an SLA.

## Still needed before submitting for review

1. Obtain a current Splunk AppInspect API report for the exact 0.4.2 package, including cloud-tag checks. The local CLI is a useful preliminary check but has fewer checks than the API.
2. Review any API warnings, failures, and skipped checks; fix or explain them before the submission.
3. Confirm app name availability and finish the listing fields in the Splunkbase draft. Proposed name: `Windows Login Review`.
4. Add genuine product screenshots if they improve the listing. If uploaded, use PNG images at 623 × 350 pixels; do not fabricate UI evidence.
5. Sign in to the publisher's Splunkbase account, accept any required publisher/distribution terms, and review the draft before submitting it.

## Submission choices to use unless the owner changes them

- Publisher: `iremkilicc` (community; not Splunk-built, Cisco-built, or partner-supported).
- Hosting: Splunkbase hosted; public download.
- Content type: App.
- License: MIT.
- Source repository and support: https://github.com/iremkilicc/windows-login-review
- Do not claim Splunk Cloud compatibility until Splunk's checks confirm it.

Splunkbase manually reviews a new listing and automatically runs validation. Approval, Cloud compatibility, and publication are Splunk decisions; none is guaranteed by the local report. References: [Splunkbase submission](https://dev.splunk.com/enterprise/docs/releaseapps/splunkbase/), [AppInspect](https://dev.splunk.com/enterprise/docs/developapps/testvalidate/appinspect/), [file standards](https://dev.splunk.com/enterprise/docs/releaseapps/splunkbase/approvalcriteria/).
