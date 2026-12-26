# Task 2: CI Failure Triage: Bugs or Flaky Tests

- Results table: [results.csv](results.csv)
- Most failed tests: [top_failing_tests.csv](top_failing_tests.csv)
- [Bug report](bug_report.md)
- [Note to the team](team_note.md)
- Script for the counts: [triage.py](triage.py)

## Data used

`results.csv` is the unchanged output of `tools/junit_to_csv.py` (9,357 rows). For the counts below:

- `run-0663 (1).xml` is a duplicate and is counted once.
- `run-0656.xml` cannot be read. `run-0606` and `run-0614` have no file.
- `run-0644`, `run-0648` and `run-0649` are left out: about half of all tests failed, with "No space left on device" errors.

## Most failed tests

Only nine tests failed in the usable runs, so the "top ten" list has nine rows.

| Test | Failed / executed | Rate |
|---|---|---|
| test_sleeper_filter_excludes_seater | 21 / 74 | 28.4% |
| test_daily_report_header_uses_ist_date | 21 / 74 | 28.4% |
| test_search_100_routes_under_2s | 13 / 74 | 17.6% |
| test_gst_refunded_on_full_cancellation | 12 / 74 | 16.2% |
| test_export_file_path_in_report | 11 / 71 | 15.5% |
| test_hold_expires_after_ttl | 9 / 74 | 12.2% |
| test_send_booking_sms_via_sandbox | 9 / 74 | 12.2% |
| test_default_sleeper_layout_has_36_bookable_berths | 7 / 74 | 9.5% |
| test_2000_pnrs_are_unique | 3 / 74 | 4.1% |

## Five tests: decision and proof

| Test | Decision | Proof from the data |
|---|---|---|
| Sleeper filter | **Real bug, still open** | Passed in run-0658 (commit ea494f9). Failed in all 21 runs from run-0660 (commit 75193b6) to the end. |
| GST refund | **Real bug, already fixed** | Failed in all 12 runs from run-0625 (commit a53e42a) to run-0636. Passes after the revert 9d099fb. Result was 9501 paise instead of 9500. |
| Report date | **Real product bug that depends on the time (not random)** | All 21 failures started between 00:00 and 01:59 IST, and every run in those hours failed. The code prints the UTC date, but the report needs the India date. |
| Seat hold expiry | **Flaky: product code is the likely cause** | Commit fbee900: passed (run-0611), failed (run-0612), passed (run-0613). `holds.py` rounds the creation time to 0.1 s (commit a41c9e2), so a hold can expire late. |
| SMS sandbox | **Flaky: network dependency** | Commit 5002bc4: error (run-0602), passed on retry (run-0603). Failures are timeouts or connection resets. |

Reproduced on the snapshot code:

```
python tools/run_suite.py -k daily_report_header --fake-now 2026-11-21T19:05:00Z
  AssertionError: '22 Nov 2026' not found in 'Sahyatri daily sales report - 21 Nov 2026'
python tools/run_suite.py -k daily_report_header --fake-now 2026-11-21T10:00:00Z
  OK
python tools/run_suite.py -k expires_after --repeat 60
  13/60 failed   (this number changes from run to run)
```

## Bad machines

| Runner | Red / all runs | Share red |
|---|---|---|
| ci-win-01 | 12 / 13 | 92% |
| ci-lin-01 | 24 / 29 | 83% |
| ci-lin-02 | 17 / 21 | 81% |
| ci-lin-03 | 13 / 17 | 76% |

- **ci-win-01 is red most often.** The export path test failed in 11 of 11 Windows runs and 0 of 60 Linux runs. It expects `/` but gets `\`. With only one Windows machine, this points to a Windows path problem rather than broken hardware.
- **ci-lin-02 is the broken machine.** All three runs left out for "No space left on device" ran on it. Its overall red share does not show this, so the error messages need to be read too.
