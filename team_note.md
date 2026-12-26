# Task 2: CI Failure Triage: Bugs or Flaky Tests

## Note to the team

First, repair the sleeper filter broken by commit 75193b6, because it has failed in every usable run since and can show passengers the wrong seat type. Next, fix the daily report date, which shows the previous day between midnight and 05:30 India time. Do not trust a single result from the seat hold expiry test or the SMS sandbox test, because both can pass and fail on the same commit. The PNR uniqueness test is also unreliable, since it failed in only 3 of 74 runs, including runs on commits where it also passed. A duplicate PNR could affect a real booking, so please open a defect for it instead of only rerunning the test. Free the disk space on ci-lin-02 and check its cleanup, as all three disk-full runs happened there. Please stop rerunning red builds until they turn green without reading which test failed and why.
