# Local verification

Executed test suites:

```text
Tue Dec 22 20:27:56 UTC 2026
Python 3.12.16
test_account_case_normalisation (test_detect.DetectionTests.test_account_case_normalisation) ... ok
test_bad_input_reports_line (test_detect.DetectionTests.test_bad_input_reports_line) ... ok
test_below_threshold (test_detect.DetectionTests.test_below_threshold) ... ok
test_dataset_exact_alert_counts_and_evidence (test_detect.DetectionTests.test_dataset_exact_alert_counts_and_evidence) ... ok
test_different_source_success_not_correlated (test_detect.DetectionTests.test_different_source_success_not_correlated) ... ok
test_distinct_accounts_not_raw_failures (test_detect.DetectionTests.test_distinct_accounts_not_raw_failures) ... ok
test_distinct_hosts_not_correlated_for_brute_force (test_detect.DetectionTests.test_distinct_hosts_not_correlated_for_brute_force) ... ok
test_exact_threshold_and_deduplication (test_detect.DetectionTests.test_exact_threshold_and_deduplication) ... ok
test_privileged_addition (test_detect.DetectionTests.test_privileged_addition) ... ok
test_rearm_after_expiry (test_detect.DetectionTests.test_rearm_after_expiry) ... ok
test_success_after_failures_and_reset (test_detect.DetectionTests.test_success_after_failures_and_reset) ... ok
test_window_boundary_inclusive (test_detect.DetectionTests.test_window_boundary_inclusive) ... ok
test_window_expiry (test_detect.DetectionTests.test_window_expiry) ... ok

----------------------------------------------------------------------
Ran 13 tests in 0.003s

OK
test_no_matches (test_timeline.TimelineTests.test_no_matches) ... ok
test_timeline_excludes_unrelated_activity (test_timeline.TimelineTests.test_timeline_excludes_unrelated_activity) ... ok

----------------------------------------------------------------------
Ran 2 tests in 0.001s

OK
test_duplicate_finding (test_compare.CompareTests.test_duplicate_finding) ... ok
test_fixture (test_compare.CompareTests.test_fixture) ... ok
test_invalid_cvss (test_compare.CompareTests.test_invalid_cvss) ... ok
test_missing_coverage (test_compare.CompareTests.test_missing_coverage) ... ok
test_priority_exposure (test_compare.CompareTests.test_priority_exposure) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.002s

OK
Checked 6 risks, 6 assets and 6 treatment actions.
Expanded: iso27001-risk
test_expected_record_exceptions (test_audit.ExerciseTests.test_expected_record_exceptions) ... ok
test_reference_integrity (test_audit.ExerciseTests.test_reference_integrity) ... ok
test_remediation_not_accepted (test_audit.ExerciseTests.test_remediation_not_accepted) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.007s

OK
Expanded: manufacturing-ot-risk
test_catchup_and_costs (test_assess.OTTests.test_catchup_and_costs) ... ok
test_cross_references (test_assess.OTTests.test_cross_references) ... ok
test_hold_until_all_approved (test_assess.OTTests.test_hold_until_all_approved) ... ok
test_vendor_exception (test_assess.OTTests.test_vendor_exception) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.004s

OK
Expanded: soc-auth-monitoring
test_expired_failures_excluded (test_lab.AuthLabTests.test_expired_failures_excluded) ... ok
test_sql_grouping_and_timestamp (test_lab.AuthLabTests.test_sql_grouping_and_timestamp) ... ok

----------------------------------------------------------------------
Ran 2 tests in 0.001s

OK
Expanded: incident-response
test_email (test_evidence.EvidenceTests.test_email) ... ok
test_packets (test_evidence.EvidenceTests.test_packets) ... ok
test_truncation (test_evidence.EvidenceTests.test_truncation) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.003s

OK
Expanded: vulnerability-management
test_baseline_and_hardened (test_http.HTTPTests.test_baseline_and_hardened) ... ok
test_header_policy_check (test_http.HTTPTests.test_header_policy_check) ... ok

----------------------------------------------------------------------
Ran 2 tests in 1.013s

OK
Expanded: cloud-identity-monitoring
test_conflicting_identifier (test_sequence.SequenceTests.test_conflicting_identifier) ... ok
test_reference_cases (test_sequence.SequenceTests.test_reference_cases) ... ok

----------------------------------------------------------------------
Ran 2 tests in 0.000s

OK
```

Additional verification: both Excel workbooks were recalculated, formula-error scanned, checked against independent source counts, tested with an editable input change and checked after export. Excel-native operation has not been tested in an installed Microsoft Excel instance. The rendered workbook views show the actual model. Live SIEM, Nessus/OpenVAS, raw capture and approved ISO/IEC conformance reviews remain pending. [GitHub Actions run 1](https://github.com/burcuucum/cybersecurity-portfolio/actions/runs/51162864158) subsequently completed successfully for Python 3.10 and 3.12, including both baseline and expanded test suites.
