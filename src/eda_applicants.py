
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "cleaned"
REPORT_DIR = BASE_DIR / "reports"
PLOT_DIR = BASE_DIR / "plots"

PLOT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_DIR / "cleaned_applicants.csv")

# 1. Numerical summary
columns = [
    "AMT_INCOME_TOTAL",
    "AMT_CREDIT",
    "AMT_ANNUITY",
    "AGE_YEARS",
    "EMPLOYMENT_YEARS"
]

print("\n========== NUMERICAL SUMMARY ==========")
print(df[columns].describe().round(2))

# 2. Default distribution
print("\n========== DEFAULT DISTRIBUTION ==========")
print(df["TARGET"].value_counts())
print("\nDefault percentage:")
print((df["TARGET"].value_counts(normalize=True) * 100).round(2))

# 3. Education distribution
print("\n========== EDUCATION DISTRIBUTION ==========")
print(df["NAME_EDUCATION_TYPE"].value_counts())

# 4. Plot numerical distributions
for col in columns:
    plt.figure(figsize=(8, 5))
    df[col].dropna().hist(bins=40)
    plt.title(f"Distribution of {col}")
    plt.xlabel(col)
    plt.ylabel("Number of applicants")
    plt.tight_layout()
    plt.savefig(PLOT_DIR / f"{col.lower()}_distribution.png")
    plt.close()

# 5. Default distribution plot
plt.figure(figsize=(7, 5))
df["TARGET"].value_counts().sort_index().plot(kind="bar")
plt.title("Default vs Non-Default Applicants")
plt.xlabel("Target (0 = Non-Default, 1 = Default)")
plt.ylabel("Number of applicants")
plt.tight_layout()
plt.savefig(PLOT_DIR / "default_distribution.png")
plt.close()

# 6. Education distribution plot
plt.figure(figsize=(9, 5))
df["NAME_EDUCATION_TYPE"].value_counts().plot(kind="bar")
plt.title("Applicant Education Distribution")
plt.xlabel("Education")
plt.ylabel("Number of applicants")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig(PLOT_DIR / "education_distribution.png")
plt.close()

print("\nEDA completed. Charts saved in:", PLOT_DIR)
