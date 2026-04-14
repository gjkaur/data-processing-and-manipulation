# Chapter 19. Combining Datasets: merge and join

**Part III.** Data Manipulation with Pandas

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
**Database-style joins** on keys: inner/left/right/outer.

```python
pd.merge(left, right, on='key', how='left')
pd.merge(left, right, left_on='a', right_on='b')
pd.merge(left, right, left_index=True, right_index=True)
```

## Cardinality
- **One-to-one:** keys unique on both sides.
- **Many-to-one:** duplicates on left expand to match right's key rows.
- **Many-to-many:** Cartesian product per key — explosive row counts.

## Suffixes
`suffixes=('_x','_y')` when both frames have non-key columns with same name.

## Gotchas
Always validate **row counts** before/after merge; watch accidental many-to-many joins.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
