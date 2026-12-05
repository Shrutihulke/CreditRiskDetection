# Credit Risk Analytics – EDA Findings

- Applicant records analysed: 307,511
- Previous-loan records analysed: 1,670,214
- Observed payment-difficulty share (TARGET=1): 8.07%
- Non-default share (TARGET=0): 91.93%

## Data interpretation notes
- The applicant data is imbalanced; only a minority of applicants have TARGET=1.
- Review skewed financial variables and flagged outliers; do not automatically delete valid extreme values.
- Missing values may be informative. Do not drop high-missingness columns without a business justification.
- Previous-loan history was aggregated by customer before joining to prevent row multiplication.
- Unmatched previous-loan customer IDs can reflect different population scope; do not delete these rows automatically.

## Hypothesis tests
- **Income mean: TARGET 0 vs TARGET 1 (Welch t-test)**: statistic=0.7307, p-value=0.465. Insufficient evidence of a difference.
- **Gender vs TARGET (Chi-square independence)**: statistic=920.8, p-value=1.129e-200. Association detected.
- **Education vs TARGET (Chi-square independence)**: statistic=1019, p-value=2.448e-219. Association detected.

## Output files
See the CSV tables and plots in `reports/eda_outputs/`.

## Limitations
- These are observational analyses and do not establish causality.
- Review small categories and test assumptions before drawing policy conclusions.
- This project is descriptive/statistical analytics; it does not train a predictive ML model.