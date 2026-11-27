# COVID-19 Vaccination Data Analysis

Explore historical vaccination rollouts and backtest a short-horizon count model for a selected country.

```sh
python -m pip install -r requirements.txt
python baseline.py
```

Use `python baseline.py --country "United States"` to select a country. The last 20% of complete observations are reserved for the test period. Inputs are weekday and earlier reported counts. The baseline uses the count from the same weekday of the previous week. The comparison is in vaccinations per day and reflects trends in the bundled historical snapshot.

[Covid_Vaccination.ipynb](Covid_Vaccination.ipynb) includes the original cross-country plots and exploratory regression experiments. The source columns in [country_vaccinations.csv](country_vaccinations.csv) record the provenance of individual series.

## Example result

For the bundled US series and its June–July 2021 holdout, gradient boosting gave a **116,718 vaccinations/day MAE**, compared with **246,466** for the previous-week baseline.
