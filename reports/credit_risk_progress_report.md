# Credit Risk Analytics – Progress Report

## Project scope
Consumer lending risk analysis using applicant and previous-loan history. The project focuses on data quality, exploratory analysis, statistical testing and business recommendations. It does not require an AI/ML model.

## Dataset and cleaning status
- Applicant records: 307,511
- Previous-loan records: 1,670,214
- Applicant duplicate customer IDs: 0
- Previous-loan duplicate loan IDs: 0
- Applicant exact duplicate rows: 0 (from prior full-data validation)
- Previous-loan exact duplicate rows: 0 (from prior full-data validation)
- Applicant default cases (TARGET=1): 24,825 (8.07%)
- Applicant non-default cases (TARGET=0): 282,686 (91.93%)

## Cleaning observations
- `DAYS_EMPLOYED=365243` is a special placeholder; 55,374 rows were converted to missing values in the cleaned output.
- Applicant income outlier/high-income flag: 3,014.
- Applicant negative financial flag: 0.
- Previous-loan negative down-payment flag: 2.
- Previous-loan zero-credit flag: 336,768.
- Previous-loan IQR outlier flags: application amount 208,019; credit amount 179,989; annuity amount 82,762.
- Infinite values in derived numeric fields: 0 in both datasets.
- Previous-loan rows with customer IDs not found in the applicant training population: 256,513 across 47,800 unique IDs. This may reflect broader historical population scope. Do not delete these records solely due to the mismatch.

## Initial applicant EDA
- Mean annual income: 168,798; median: 147,150.
- Mean credit amount: 599,026; median: 513,531.
- Mean age: 43.91 years; median: 43.12 years.
- Mean employment duration among non-missing values: 6.53 years; median: 4.51 years.
- Income maximum: 117,000,000, indicating a strongly right-skewed distribution and a need for careful outlier review.
- Education counts: Secondary / secondary special 218,391; Higher education 74,863; Incomplete higher 10,277; Lower secondary 3,816; Academic degree 164.

## Feature screening
Applicant features with high missingness include property-related fields, `OWN_CAR_AGE` (65.99%) and `EXT_SOURCE_1` (56.38%). Previous-loan interest-rate fields `RATE_INTEREST_PRIMARY` and `RATE_INTEREST_PRIVILEGED` have 99.64% missingness and are candidates for exclusion from analyses, subject to business relevance. High missingness alone is not a sufficient reason to discard a feature.

## Remaining analysis
Run the supplied notebooks against the cleaned local CSVs to generate:
- Complete missingness and quality tables
- Default rates by income, age, education, gender, housing and occupation
- Multivariate cross-tabulations
- Statistical tests (income comparison, gender/default association, education/default association)
- Previous-loan history aggregated to applicant level
- Correlation analysis
- EDA findings report and charts

## Methodological cautions
1. Do not automatically delete IQR outliers; financial data can be skewed and extreme values can be genuine.
2. Do not delete unmatched previous-loan customer IDs without confirming source population scope.
3. Aggregate previous-loan records by `SK_ID_CURR` before joining to applicant-level data; one applicant may have many historical loan applications.
4. Interpret p-values alongside effect size, assumptions and business relevance.
5. This is descriptive and statistical analysis, not causal inference or a predictive model.
