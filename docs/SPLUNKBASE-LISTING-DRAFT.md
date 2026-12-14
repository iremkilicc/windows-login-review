# Splunkbase listing draft — version 0.4.3 candidate

Draft only. Not submitted, published, or approved.

## Basic listing choices

- App name: Windows Login Review (check name availability in Splunkbase)
- Publisher: iremkilicc
- App type: App
- Hosting: Splunkbase hosted
- Access: Anyone can download
- License: MIT License
- Source and issue tracker: https://github.com/iremkilicc/windows-login-review
- Support level: community project; no SLA
- Compatibility: Splunk Enterprise 10.6.2, patch 5 was exercised with synthetic training events. Splunk Cloud compatibility and real Windows log mappings are not established.

## Short description

Investigate Windows 4624 and 4625 authentication events with explainable review candidates and evidence drilldowns.

## Full description

Windows Login Review is a focused, read-only Splunk app for investigating existing Windows Security authentication events 4624 (successful logon) and 4625 (failed logon). It summarizes activity and data health, highlights fixed-window bursts of failures, activity across multiple accounts, and successful logons following failures, then links findings to the underlying records.

The app includes account, source IP, time-range, and evidence views, plus a separate Training view for the project's synthetic lab. Findings are investigation leads, not proof of compromise. The app does not collect logs, repair indexed timestamps, contact external services, assign privileges, block traffic, or take automated response actions.

The package was exercised with synthetic training events on Splunk Enterprise 10.6.2, patch 5. Real Windows Security data and Splunk Cloud compatibility have not been established. Review the included README for field mappings, time behavior, limits, installation, and troubleshooting.

## Version 0.4.3 candidate notes

- Updated the in-app support link to the public GitHub issue tracker.
- Clarified the previously tested Splunk Enterprise patch version in package documentation.
- No SPL searches or dashboards changed from 0.4.2.

## Claims to avoid

Do not claim Splunk endorsement or certification, Splunk Cloud compatibility, universal Windows field compatibility, guaranteed attack detection, production-scale performance, or automated incident response. Do not mark compatibility with versions that were not actually exercised.
