
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "cleaned"

applicants = pd.read_csv(DATA_DIR / "cleaned_applicants.csv")
previous = pd.read_csv(DATA_DIR / "cleaned_previous_loans.csv")

print("\n========== APPLICANT VALIDATION ==========")

print("Rows:", len(applicants))
print("Duplicate customer IDs:", applicants["SK_ID_CURR"].duplicated().sum())

for col in ["HIGH_INCOME_FLAG", "NEGATIVE_FINANCIAL_FLAG"]:
    print(f"{col}: {applicants[col].sum()}")

print("\n========== PREVIOUS LOAN VALIDATION ==========")

print("Rows:", len(previous))
print("Duplicate loan IDs:", previous["SK_ID_PREV"].duplicated().sum())

for col in [
    "NEGATIVE_DOWN_PAYMENT_FLAG",
    "ZERO_CREDIT_FLAG",
    "AMT_APPLICATION_OUTLIER_FLAG",
    "AMT_CREDIT_OUTLIER_FLAG",
    "AMT_ANNUITY_OUTLIER_FLAG"
]:
    print(f"{col}: {previous[col].sum()}")

print("\n========== INFINITE VALUE CHECK ==========")

for name, df in [
    ("Applicants", applicants),
    ("Previous loans", previous)
]:
    numeric = df.select_dtypes(include="number")
    print(name, "infinite values:", numeric.isin([float("inf"), float("-inf")]).sum().sum())

print("\n========== REFERENTIAL INTEGRITY ==========")

unknown_customers = (
    ~previous["SK_ID_CURR"].isin(applicants["SK_ID_CURR"])
).sum()

print("Previous loans with unknown customer IDs:", unknown_customers)


print("\n========== CUSTOMER ID INVESTIGATION ==========")

print("Applicant ID dtype:", applicants["SK_ID_CURR"].dtype)
print("Previous loan ID dtype:", previous["SK_ID_CURR"].dtype)

print("Unique applicant IDs:", applicants["SK_ID_CURR"].nunique())
print("Unique previous-loan customer IDs:", previous["SK_ID_CURR"].nunique())

unknown = previous.loc[
    ~previous["SK_ID_CURR"].isin(applicants["SK_ID_CURR"]),
    "SK_ID_CURR"
]

print("Unknown previous-loan records:", len(unknown))
print("Unique unknown customer IDs:", unknown.nunique())
print("Sample unknown IDs:")
print(unknown.drop_duplicates().head(10).to_list())
