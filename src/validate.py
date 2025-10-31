import pandas as pd, pathlib
df = pd.read_csv("data/dm.csv")
issues = []
if df["AGE"].min() < 18 or df["AGE"].max() > 90:
    issues.append(("AGE_RANGE","AGE out of [18,90]","FAIL"))
if df["USUBJID"].isna().any():
    issues.append(("USUBJID_NOT_NULL","Null USUBJID","FAIL"))
if not issues:
    issues.append(("ALL_CHECKS","All checks passed","PASS"))
pathlib.Path("outputs").mkdir(parents=True, exist_ok=True)
pd.DataFrame(issues, columns=["Check","Detail","Status"]).to_csv("outputs/quality_report.csv", index=False)
print("✅ Wrote outputs/quality_report.csv")
