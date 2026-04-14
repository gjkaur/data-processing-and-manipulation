# Chapter 7. Aggregations: min, max, and Everything in Between

**Part II.** Introduction to NumPy

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Summarize data along axes: sums, means, min/max, and **NaN-safe** variants.

## Axis mental model

For 2D `arr` with shape `(rows, cols)`:
- `axis=0` — collapse **rows** → result has one value per column.
- `axis=1` — collapse **columns** → one value per row.

```python
np.sum(arr, axis=0, keepdims=True)   # shape (1, cols) for later broadcasting
```

## Common reductions
`np.sum`, `np.prod`, `np.mean`, `np.std`, `np.var`, `np.min`, `np.max`, `np.argmin`, `np.argmax`, `np.median`.

## NaNs
If data can contain `np.nan`, use **`np.nansum`**, `np.nanmean`, `np.nanmin`, ... or clean first.

## Boolean reductions
```python
np.any(mask, axis=1)
np.all(mask, axis=1)
```

## Example: column demean
```python
X - X.mean(axis=0, keepdims=True)
```

## Gotchas
- Default `axis=None` reduces **whole array** to one scalar.
- `median` may copy/sort internally — slower than `mean` on huge arrays.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
