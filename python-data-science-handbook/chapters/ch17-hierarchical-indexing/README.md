# Chapter 17. Hierarchical Indexing

**Part III.** Data Manipulation with Pandas

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Use **MultiIndex** for higher-dimensional data in a 2D DataFrame (hierarchical rows/columns).

## Build
```python
pd.MultiIndex.from_product([['a','b'], [1,2]])
pd.MultiIndex.from_arrays([labels1, labels2])
```

## Index / slice
```python
df.loc['a'] # partial selection
df.loc[('a', 1), :]         # full tuple key
df.xs(1, level='sub')       # take one level value
```

## Stack / unstack
Move levels between index and columns — pivot-like without aggregation.

## Sort
`df.sort_index()` — many multi-index ops **require** sorted levels for performance/correctness.

## Gotchas
Unsorted multi-index can make slicing **slow** or raise `PerformanceWarning` — sort first.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
