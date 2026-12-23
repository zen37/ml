# Telco Churn notes

Dataset: IBM Telco Customer Churn, 7,043 customers, 21 columns. Target: `Churn` (26.5% of customers left).

Notebooks: `notebooks/01_eda.ipynb` (exploration), `notebooks/02_baseline.ipynb` (baseline model).

## EDA findings

1. **The first year is the riskiest.** Churn is 47.4% in the first 12 months, vs 9.5% beyond 48 months.
2. **Among customers free to leave (month-to-month, 42.7% churn), churn concentrates in short-tenure, fiber optic and electronic-check customers.** Within this group: first year 51.4% vs 26.0% beyond 48 months; fiber optic 54.6% vs DSL 32.2%; electronic check 53.7% vs 31.6–34.1% for other payment methods.
3. **Fiber optic customers churn about twice as often as DSL customers.** 41.9% vs 19.0% overall.

## Baseline model findings

Setup: stratified 80/20 train/validation split (5,634 / 1,409 customers, 26.5% churn in both); logistic regression on 45 features (19 columns after one-hot encoding), missing `TotalCharges` filled with 0.

1. **The features carry real signal.** Accuracy 0.806 vs 0.735 for a baseline that always predicts "No"; ROC-AUC 0.842 vs 0.5.
2. **At the default 50% cutoff the model misses 44% of churners.** Of 374 customers who churned, it caught 209 (recall 0.56) and missed 165. Of 318 it flagged, 209 churned (precision 0.66) and 109 were false alarms. Accuracy hides this.
3. **The most confident missed churners look loyal by every pattern in the data.** Tenure 48–72 months, one- or two-year contract, DSL, automatic payment; predicted churn probability 0.5–2.6%. Nothing in the columns marks them as at risk (no contract end date, for example).
4. **The most confident false alarms have every risk factor.** New customers (2–7 months), month-to-month, fiber optic, electronic check; predicted probability about 81%. Of the 631 customers in the data with this profile, 71.2% churned, so about 3 in 10 stay: these are ordinary cases, not model failures.

## Data notes

- `TotalCharges` has 11 missing values: new customers with `tenure = 0` who haven't been billed yet. All have `Churn = No`.
- `gender` and `PhoneService` show almost no relation to churn.

## Caveats

- Fiber optic, electronic check, and missing add-ons (security, tech support) overlap, so their separate effects can't be told apart with these tables.
- These are associations, not causes. The model's validation score shows the features carry signal, but each individual finding was found by searching the data and is not separately tested.
- Model results come from one validation split of 1,409 customers, so small differences in the scores shouldn't be over-read.