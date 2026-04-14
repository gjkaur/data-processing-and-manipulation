# Chapter 16. Handling Missing Data

**Part III.** Data Manipulation with Pandas

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Represent and fix **missing** values: `NaN`, `None`, and pandas **nullable** dtypes.

## Sentinels
| Value | Typical meaning |
|-------|-----------------|
| `np.nan` | Missing float (propagates in math) |
| `None` | Often forces `object` dtype |
| `pd.NA` | Missing for nullable Int/string/bool |

## Detect
```python
df.isna() / df.notna()
```

## Drop / fill
```python
df.dropna(how='any', axis=0)
df.fillna(0)
df.fillna(method='ffill')  # or .ffill() in modern pandas
df.interpolate()
```

## Nullable dtypes
```python
s = pd.Series([1, None, 3], dtype='Int64')
```

## Gotchas
- `==` with `np.nan` is **False**; use `isna`.
- Groupby often **excludes** NaN keys by default — pass `dropna=False` if you need them.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
