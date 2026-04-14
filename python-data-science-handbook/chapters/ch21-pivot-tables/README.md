# Chapter 21. Pivot Tables

**Part III.** Data Manipulation with Pandas

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Build **Excel-style pivot tables**: aggregate a **values** column by row/column keys.

```python
df.pivot_table(values='sales', index='region', columns='quarter', aggfunc='sum', fill_value=0)
```

## Multiple stats
`aggfunc=[np.sum, np.mean]` or dict per values column.

## Margins
`margins=True` adds row/column subtotals.

## vs `pivot`
`pivot` is **no aggregation** (must be unique index pairs); `pivot_table` aggregates duplicates.

## Gotchas
Multi-index index/columns from lists: `index=['a','b']`.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
