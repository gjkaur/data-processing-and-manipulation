# Chapter 9. Comparisons, Masks, and Boolean Logic

**Part II.** Introduction to NumPy

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Build **boolean masks**, combine them logically, and **filter** array elements by condition.

## Comparisons are ufuncs
`>`, `<`, `>=`, `<=`, `==`, `!=` return **boolean arrays** of the same shape.

## Counting True
```python
np.count_nonzero(x > 0)
np.sum(x > 0)          # True treated as 1
```

## Combine masks (elementwise)
Use **`&` `|` `~`**, not `and`/`or`:
```python
(x > 0) & (x < 10)
~np.isnan(a)
```

## Extract with mask
```python
x[mask] # 1D result of selected elements
```

## Chained comparisons (Python)
`0 < x < 10` works for **scalars**; for arrays use `(x > 0) & (x < 10)`.

## `np.where`
```python
np.where(cond, a, b)   # choose a or b elementwise
```

## Gotchas
- Operator precedence: `a > 0 & a < 10` is wrong — **parentheses** required.
- `x[x > 0] = 0` assigns via advanced indexing — works but understand copy/view behavior.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
