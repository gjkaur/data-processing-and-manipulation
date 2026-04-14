# Chapter 20. Aggregation and Grouping

**Part III.** Data Manipulation with Pandas

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
**Split-apply-combine:** group rows by key, compute aggregates or transforms per group.

```python
g = df.groupby('region')
g['sales'].sum()
g.agg({'sales': ['sum','mean'], 'units': 'max'})
```

## `transform`
Same **shape** as original — z-score per group, fill group means, etc.
```python
df['z'] = df.groupby('g')['x'].transform(lambda s: (s - s.mean()) / s.std())
```

## `filter`
Keep/drop whole groups by predicate on group DataFrame.

## `apply`
General Python loop per group — **flexible, slow**; prefer built-ins when possible.

## Split keys
Multiple columns: `groupby(['a','b'])`, or callable/index array.

## Gotchas
**Categorical** groupby: `observed=False` includes unused categories — can surprise you.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
