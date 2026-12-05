
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "cleaned"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)

datasets = {
    "applicants": "cleaned_applicants.csv",
    "previous_loans": "cleaned_previous_loans.csv"
}

def create_feature_report(name, filename):
    df = pd.read_csv(DATA_DIR / filename)

    report = pd.DataFrame({
        "Feature": df.columns,
        "Data_Type": df.dtypes.astype(str).values,
        "Missing_Percentage": (
            df.isnull().mean().values * 100
        ).round(2),
        "Unique_Values": df.nunique().values
    })

    def classify(row):
        if row["Feature"] in ["SK_ID_CURR", "SK_ID_PREV", "TARGET"]:
            return "Keep - Important identifier/target"

        if row["Missing_Percentage"] >= 90:
            return "Review - Very high missingness"

        if row["Missing_Percentage"] >= 50:
            return "Review - High missingness"

        if row["Missing_Percentage"] >= 30:
            return "Review - Moderate missingness"

        return "Retain candidate"

    report["Initial_Decision"] = report.apply(
        classify, axis=1
    )

    report = report.sort_values(
        "Missing_Percentage",
        ascending=False
    )

    output = REPORT_DIR / f"{name}_feature_selection.csv"
    report.to_csv(output, index=False)

    print(f"\n{name.upper()} FEATURE REPORT")
    print(report.head(15).to_string(index=False))
    print("\nSaved:", output)


for name, filename in datasets.items():
    create_feature_report(name, filename)
