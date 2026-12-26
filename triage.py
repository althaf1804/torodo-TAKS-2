"""Rebuild the counts in README.md.
Run from the kit folder:  python triage.py   (needs pandas, results.csv, ci_runs.csv)"""
import pandas as pd

runs = pd.read_csv("ci_runs.csv")
r = pd.read_csv("results.csv")
r = r[r.source_file != "run-0663 (1).xml"]          # duplicated file
r["bad"] = r.outcome.isin(["failed", "error"])
share = r.groupby("run_id").bad.mean()
broken = sorted(share[share > 0.2].index)           # CI machine broke
r = r[~r.run_id.isin(broken) & (r.outcome != "skipped")].merge(runs, on="run_id")
r["test"] = r.classname + "." + r["name"]

top = r.groupby("test").agg(failed_runs=("bad", "sum"), executed_runs=("bad", "size"))
top = top[top.failed_runs > 0].sort_values("failed_runs", ascending=False).head(10)
top["fail_rate_pct"] = (100 * top.failed_runs / top.executed_runs).round(1)
top.to_csv("top_failing_tests.csv")
print(top.to_string())

print("\nBroken runs left out:")
print(runs[runs.run_id.isin(broken)][["run_id", "runner"]].to_string(index=False))

runs["red"] = runs.result != "passed"
print("\nRed runs per runner (all runs):")
print(runs.groupby("runner").red.agg(["sum", "size", "mean"]))

export = r[r.test.str.endswith("test_export_file_path_in_report")]
print("\nExport path test by OS:")
print(export.groupby("runner_os").bad.agg(["sum", "size"]))

date = r[r.test.str.endswith("test_daily_report_header_uses_ist_date")]
hour = (pd.to_datetime(date.started_at_utc) + pd.Timedelta("5h30m")).dt.hour
print("\nReport date test by IST hour:")
print(date.groupby(hour).bad.agg(["sum", "size"]))
