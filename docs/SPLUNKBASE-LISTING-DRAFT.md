# Listing draft — not submitted

Name candidate: Windows Login Review
Author: iremkilicc
Support/contact: https://github.com/iremkilicc (owner-provided profile; dedicated repository issue tracker pending)
License: MIT License (owner approved public use, modification, and redistribution with copyright and license notice retained).
Platform: Splunk Enterprise; select only versions actually tested at release
Cloud: not validated

## Short description
Investigate Windows authentication failures and subsequent successes using
explainable candidate tables and evidence drilldowns.

## Description
Windows Login Review is a focused, read-only authentication investigation app
for existing Windows Security events 4624 and 4625 in Splunk Enterprise.
It offers success/failure summaries, data-health counts, source/account views,
fixed-window failure and multi-account candidates, and success-after-failure
investigation candidates. Row links open contextual evidence tables with readable
outcomes, logon types and raw records. Thresholds are adjustable.

A separate Training view supports the project's reproducible synthetic CSV lab.
The app does not ingest data, repair indexed timestamps, contact external APIs,
block traffic, assign users new privileges or assert that a candidate is a
confirmed attack. Field mappings, time semantics, display limits and known benign
explanations are documented in the packaged README.

## Release notes
0.3.0 candidate: separate native/training views, evidence drilldowns, explanatory
labels, adjustable thresholds, package metadata and English core documentation.
Runtime verification and AppInspect results must be attached before publication.

## Claims deliberately not made
No Splunk certification/endorsement, guaranteed brute-force detection, production
throughput, universal Windows field compatibility, automatic incident response,
or Cloud approval. No "first", "unique" or "AI-powered" claims.


