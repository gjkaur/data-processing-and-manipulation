# Chapter 18. Combining Datasets: concat and append

**Part III.** Data Manipulation with Pandas

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
**Concatenate** tables along rows or columns; optional **hierarchical keys** for source id.

```python
pd.concat([df1, df2], axis=0, ignore_index=True)
pd.concat(parts, axis=0, keys=['2020','2021']) # adds index level
```

## Join semantics
`join='outer'` (union of index) vs `inner` (intersection).

## Duplicates
Concat does **not** dedupe index — check `df.index.duplicated()`.

## `append`
Removed in modern pandas — use **`concat`** on a list.

## Gotchas
Column sets: outer concat introduces **NaNs** for missing columns.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
