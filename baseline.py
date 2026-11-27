import argparse
from pathlib import Path

import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error

parser = argparse.ArgumentParser(description='Backtest daily vaccination counts for one country.')
parser.add_argument('--country', default='United States')
args = parser.parse_args()
data = pd.read_csv(Path(__file__).with_name('country_vaccinations.csv'), parse_dates=['date'])
records = data.loc[data['country'].eq(args.country)].set_index('date')['daily_vaccinations']
if records.empty:
    parser.error('The country was not found in the dataset.')
counts = records.sort_index().asfreq('D')
calendar = pd.DataFrame({'actual': counts, 'weekday': counts.index.dayofweek.to_numpy()})
for lag in (1, 7, 14):
    calendar[f'lag_{lag}'] = counts.shift(lag)
calendar = calendar.dropna()
if len(calendar) < 50:
    parser.error('At least 50 complete observations are required after lagging.')
split = int(.8 * len(calendar))
train, test = calendar.iloc[:split], calendar.iloc[split:]
features = ['weekday', 'lag_1', 'lag_7', 'lag_14']
model = HistGradientBoostingRegressor(random_state=42).fit(train[features], train['actual'])
print(f'{args.country} | test {test.index[0].date()}–{test.index[-1].date()}')
for name, predict in {'previous week': test['lag_7'], 'gradient boosting': model.predict(test[features]).clip(min=0)}.items():
    print(f'{name:20} MAE {mean_absolute_error(test.actual, predict):,.0f} vaccinations/day')
