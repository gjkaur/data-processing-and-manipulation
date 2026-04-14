# Chapter 14. Data Indexing and Selection

**Part III.** Data Manipulation with Pandas

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Select rows/columns **predictably** using `loc` (labels), `iloc` (positions), and `[]` (context-dependent).

## Series selection
```python
s['row_label']     # label
s[0]               # position when index allows it — can be ambiguous; prefer loc/iloc
s.loc['a'] # always label
s.iloc[0]          # always position
```

## DataFrame `[]`
- `df['col']` — column by name.
- `df[boolean_mask]` — **row** filter by boolean Series aligned to index.

## `loc` — label slices (end **inclusive**)
```python
df.loc['a':'c', ['x','y']]
df.loc[df['x'] > 0, :]
```

## `iloc` — integer positions (end **exclusive**, Python-like)
```python
df.iloc[0:3, [0, 2]]
```

## Gotchas
- Chained indexing `df['a']['b']` can break assignment — use `.loc[row, col] =` in one shot.
- Duplicate index labels: `loc` may return **multiple** rows.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
