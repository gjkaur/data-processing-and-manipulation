# Chapter 12. Structured Data: NumPy's Structured Arrays

**Part II.** Introduction to NumPy

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Store **tabular** rows in one array using **structured dtypes** (named fields) before jumping to pandas.

## Define dtype
```python
dtype = [('x', 'f8'), ('y', 'f8'), ('id', 'i4')]
data = np.zeros(10, dtype=dtype)
data['x'] = ...
```

## Create from records
```python
np.array([(1., 2., 3)], dtype=dtype)
```

## Access

`data['x']` is often a **view** over that field column.

## When to prefer pandas
Joins, heterogeneous types, missing data, time series — **pandas** is usually simpler than `numpy.lib.recfunctions`.

## Gotchas
- Structured arrays are still **NumPy** — no index labels, limited SQL-like ops compared to DataFrames.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
