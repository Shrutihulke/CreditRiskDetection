
import pandas as pd
import numpy as np
from pathlib import Path

# --------------------------------------------------
# PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "checkdata"
OUTPUT_DIR = BASE_DIR / "data" / "cleaned"
REPORT_DIR = BASE_DIR / "reports"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# APPLICANT DATA CLEANING
# --------------------------------------------------

def clean_applicants():

    print("\nLoading applicant dataset...")

    df = pd.read_csv(
        DATA_DIR / "credit_risk_applicants.csv"
    )

    original_rows = len(df)

    # Remove exact duplicate rows
    df = df.drop_duplicates()

    # Replace special employment placeholder
    df["DAYS_EMPLOYED"] = df["DAYS_EMPLOYED"].replace(
        365243, np.nan
    )

    # Handle unknown gender category
    df["CODE_GENDER"] = df["CODE_GENDER"].replace(
        "XNA", "Unknown"
    )

    # Standardize missing categorical values
    categorical_cols = df.select_dtypes(
        include=["object"]
    ).columns

    for col in categorical_cols:
        df[col] = df[col].fillna("Unknown")

    # Feature engineering
    df["AGE_YEARS"] = -df["DAYS_BIRTH"] / 365.25

    df["EMPLOYMENT_YEARS"] = (
        -df["DAYS_EMPLOYED"] / 365.25
    )

    df["CREDIT_INCOME_RATIO"] = (
        df["AMT_CREDIT"] / df["AMT_INCOME_TOTAL"]
    )

    df["ANNUITY_INCOME_RATIO"] = (
        df["AMT_ANNUITY"] / df["AMT_INCOME_TOTAL"]
    )

    # Flag suspicious financial values
    df["HIGH_INCOME_FLAG"] = (
        df["AMT_INCOME_TOTAL"] >
        df["AMT_INCOME_TOTAL"].quantile(0.99)
    ).astype(int)

    df["NEGATIVE_FINANCIAL_FLAG"] = (
        df[
            ["AMT_INCOME_TOTAL", "AMT_CREDIT",
             "AMT_ANNUITY", "AMT_GOODS_PRICE"]
        ].lt(0).any(axis=1)
    ).astype(int)

    # Save cleaned dataset
    df.to_csv(
        OUTPUT_DIR / "cleaned_applicants.csv",
        index=False
    )

    # Quality report
    report = pd.DataFrame({
        "Missing_Count": df.isnull().sum(),
        "Missing_Percentage": (
            df.isnull().mean() * 100
        ).round(2)
    })

    report.to_csv(
        REPORT_DIR / "applicant_cleaning_report.csv"
    )

    print("\nApplicant cleaning completed!")
    print("Original rows:", original_rows)
    print("Final rows:", len(df))
    print("Columns:", len(df.columns))

    return df


# --------------------------------------------------
# PREVIOUS LOAN DATA CLEANING
# --------------------------------------------------

def clean_previous_loans():

    print("\nLoading previous loan dataset...")

    df = pd.read_csv(
        DATA_DIR / "credit_risk_previous_loans.csv"
    )

    original_rows = len(df)

    # Remove exact duplicate rows
    df = df.drop_duplicates()

    # Standardize missing categorical values
    categorical_cols = df.select_dtypes(
        include=["object"]
    ).columns

    for col in categorical_cols:
        df[col] = df[col].fillna("Unknown")

    # Flag negative down payments
    df["NEGATIVE_DOWN_PAYMENT_FLAG"] = (
        df["AMT_DOWN_PAYMENT"] < 0
    ).fillna(False).astype(int)

    # Flag zero-credit applications
    df["ZERO_CREDIT_FLAG"] = (
        df["AMT_CREDIT"] == 0
    ).fillna(False).astype(int)

    # Flag extreme financial values using IQR
    for col in [
        "AMT_APPLICATION",
        "AMT_CREDIT",
        "AMT_ANNUITY"
    ]:

        q1 = df[col].quantile(0.25)
        q3 = df[col].quantile(0.75)
        iqr = q3 - q1

        df[f"{col}_OUTLIER_FLAG"] = (
            (df[col] < q1 - 1.5 * iqr) |
            (df[col] > q3 + 1.5 * iqr)
        ).fillna(False).astype(int)

    # Save cleaned dataset
    df.to_csv(
        OUTPUT_DIR / "cleaned_previous_loans.csv",
        index=False
    )

    # Quality report
    report = pd.DataFrame({
        "Missing_Count": df.isnull().sum(),
        "Missing_Percentage": (
            df.isnull().mean() * 100
        ).round(2)
    })

    report.to_csv(
        REPORT_DIR / "previous_loan_cleaning_report.csv"
    )

    print("\nPrevious loan cleaning completed!")
    print("Original rows:", original_rows)
    print("Final rows:", len(df))
    print("Columns:", len(df.columns))

    return df


# --------------------------------------------------
# MAIN EXECUTION
# --------------------------------------------------

if __name__ == "__main__":

    applicants = clean_applicants()

    previous_loans = clean_previous_loans()

    print("\n" + "=" * 50)
    print("DATA CLEANING PIPELINE COMPLETED")
    print("=" * 50)

    print("\nGenerated files:")
    print(OUTPUT_DIR)
    print(REPORT_DIR)
