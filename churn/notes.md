# Telco Churn: EDA notes

Dataset: IBM Telco Customer Churn, 7,043 customers, 21 columns. Target: `Churn` (26.5% of customers left).
Notebook: `notebooks/01_eda.ipynb`

## Key findings

1. **The first year is the riskiest.** Churn is 47.4% in the first 12 months, vs 9.5% beyond 48 months.
2. **Among customers free to leave (month-to-month, 42.7% churn), churn concentrates in short-tenure, fiber optic and electronic-check customers.** Within this group: first year 51.4% vs 26.0% beyond 48 months; fiber optic 54.6% vs DSL 32.2%; electronic check 53.7% vs 31.6–34.1% for other payment methods.
3. **Fiber optic customers churn about twice as often as DSL customers.** 41.9% vs 19.0% overall.

## Data notes

- `TotalCharges` has 11 missing values: new customers with `tenure = 0` who haven't been billed yet. All have `Churn = No`. To handle in cleaning (fill with 0 or drop).
- `TotalCharges` is highly correlated with `tenure` (0.83), so it adds little new information.
- `gender` and `PhoneService` show almost no relation to churn.

## Caveats

- Contract type gives the largest gap (month-to-month 42.7% vs two-year 2.8%), but it is partly structural: longer contracts limit when a customer can leave.
- Fiber optic, electronic check, and missing add-ons (security, tech support) overlap, so their separate effects can't be told apart with these tables.
- These are associations, not causes. The patterns were found by searching this data, so they still need to be checked on held-out data.
