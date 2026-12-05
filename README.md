# CreditRiskDetection – Analysis Deliverables

## Included
- `notebooks/01_data_quality_and_feature_screening.ipynb`
- `notebooks/02_eda_hypothesis_testing_and_findings.ipynb`
- `reports/credit_risk_progress_report.md`

## Run locally
1. Extract this folder into your existing `CreditRiskDetection` project, merging the `notebooks` and `reports` folders.
2. Ensure these files exist:
   - `data/cleaned/cleaned_applicants.csv`
   - `data/cleaned/cleaned_previous_loans.csv`
3. Install dependencies in your project virtual environment:
   `python -m pip install pandas numpy matplotlib scipy jupyter`
4. From the `CreditRiskDetection` project root, launch:
   `jupyter notebook`
5. Open and run all cells in order in notebook 01, then notebook 02.

The notebooks read the cleaned CSVs from `data/cleaned/` and write generated tables/charts to `reports/` and `reports/eda_outputs/`. They do not overwrite the cleaned source CSVs.

## Note
The progress report includes only results already provided in the conversation. Full bivariate/multivariate and statistical test results are calculated from your local datasets when notebook 02 is run. This is necessary because the full CSV data is stored on your computer and was not uploaded here.
