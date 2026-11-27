# Historical Vaccination Counts

Explores reported vaccination rollouts and benchmarks short-horizon daily counts for a selected country.

[Run the project](#quick-start) · [Verification](#verification) · [Files](#repository-map)

| | |
| --- | --- |
| Stack | Python · pandas · Gradient boosting |
| Entry point | [`baseline.py`](baseline.py) |
| Focus | time-series · data-analysis · gradient-boosting · vaccination-data |

## How it works

`Country series → daily lags → chronological holdout → compare with prior-week counts`

## Quick start

```sh
python -m pip install -r requirements.txt
python baseline.py
```

Use `python baseline.py --country "United States"` to select a country. The last 20% of complete observations are reserved for the test period. Inputs are weekday and earlier reported counts. The baseline uses the count from the same weekday of the previous week. The comparison is in vaccinations per day and reflects trends in the bundled historical snapshot.

[Covid_Vaccination.ipynb](Covid_Vaccination.ipynb) includes the original cross-country plots and exploratory regression experiments. The source columns in [country_vaccinations.csv](country_vaccinations.csv) record the provenance of individual series.

## Verification

For the bundled US test period, gradient boosting MAE was 116,718 vaccinations per day versus 246,466 for the previous-week baseline.

## Repository map

| Path | Purpose |
| --- | --- |
| [`baseline.py`](baseline.py) | Chronological benchmark |
| [`Covid_Vaccination.ipynb`](Covid_Vaccination.ipynb) | Exploratory analysis |
| [`country_vaccinations.csv`](country_vaccinations.csv) | Historical series |

## Scope

The dated dataset reflects reporting patterns in a historical snapshot. Results do not measure present-day conditions.
