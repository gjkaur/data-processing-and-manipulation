# Chapter 23. Working with Time Series

**Part III.** Data Manipulation with Pandas

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Parse timestamps, index by time, **resample**, roll, and shift — time series bread-and-butter.

## Parsing
```python
pd.to_datetime(['2020-01-01', '2020-02-01'])
pd.to_datetime(df['ts'], unit='s')
```

## Indexing
With `DatetimeIndex`: `ts['2015-01':'2015-03']` (inclusive string slices).

## Frequencies
`pd.date_range('2020-01-01', periods=48, freq='H')`

## Resample
```python
ts.resample('M').mean() # month end rollups (alias may vary by pandas version)
ts.rolling(7).mean()
ts.shift(1)
```

## Time zones
`tz_localize`, `tz_convert` — keep **aware** vs **naive** straight.

## Gotchas
**DST** jumps: parsing ambiguous local times needs `ambiguous=` / `nonexistent=` policies.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
