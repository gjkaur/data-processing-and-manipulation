# Chapter 15. Operating on Data in Pandas

**Part III.** Data Manipulation with Pandas

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Do arithmetic on Series/DataFrames when **indices (and columns) don't match** — pandas **aligns** first.

## Alignment rule
Operations line up on **shared index labels**; missing pairs become **NaN** unless you pass `fill_value`.

```python
s1 + s2
s1.add(s2, fill_value=0)
```

## DataFrames
Align on **both** index and columns. Outer join style for `+` etc.

## NumPy ufuncs
`np.exp(df)` preserves index/columns.

## Broadcasting a Series across columns
```python
df.subtract(df.mean(axis=1), axis=0)
```
`axis=` tells which axis to **match** against.

## Gotchas
- **Silently introduced NaNs** after alignment — inspect `isna()` when debugging pipelines.
- Mixed dtypes columns may upcast to `object` if you force incompatible ops.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
