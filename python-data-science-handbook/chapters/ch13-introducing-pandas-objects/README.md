# Chapter 13. Introducing Pandas Objects

**Part III.** Data Manipulation with Pandas

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal

Know the three pandas objects: **Series** (1D labeled), **DataFrame** (2D table), **Index** (axis labels).

## Series
```python
s = pd.Series({'a': 1, 'b': 2}, name='vals')
s.values   # ndarray backing
s.index    # Index object
```
Acts like **array + dict**: integer and label access both exist.

## DataFrame
```python
df = pd.DataFrame({'col_a': [1,2], 'col_b': [3,4]})
df.dtypes
df.columns
df.index
```
Think: ordered dict of **columns** (each column is a Series sharing the index).

## Index
Immutable, ordered (often); supports set-like ops for **alignment** (`union`, `intersection`).

## Construction shortcuts
`pd.read_csv`, `pd.read_excel`, `from_records`, `DataFrame(np_array, columns=...)`.

## Gotchas
- A single column `df['x']` is a **Series**; `df[['x']]` is a **DataFrame** with one column.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
