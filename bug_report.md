# Task 2: CI Failure Triage: Bugs or Flaky Tests

## Bug report

**Title:** Sleeper filter also returns semi-sleeper buses

**Started by:** commit `75193b6`, 2026-12-01 06:05 UTC, author D03, "search: merge sleeper and semi-sleeper filters" (changed `sahyatri/search/filters.py`)

**What fails:** `tests.test_search.SearchFilterTest.test_sleeper_filter_excludes_seater`

**Expected:** filtering for sleeper shows no `SEMI_SLEEPER` results.

**Actual:** `AssertionError: 'SEMI_SLEEPER' unexpectedly found in ['SLEEPER', 'SEMI_SLEEPER']`

**How to see it:**
1. Open `junit/run-0660.xml`, the first run on this commit, and search for the test name.
2. Compare with `junit/run-0658.xml` (commit `ea494f9`), where the test passes.
3. The test failed in all 21 usable runs from run-0660 to run-0680, including retries.

**Impact:** passengers who ask for a sleeper may be shown semi-sleeper buses and could book the wrong kind of seat.

**Suggested action:** D03 to restore separate filters. The commit message suggests the merge may have been intended, so the product owner should confirm. If it was intended, the screen label and the test need to change.
