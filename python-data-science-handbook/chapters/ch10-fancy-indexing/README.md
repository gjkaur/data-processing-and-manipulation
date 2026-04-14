# Chapter 10. Fancy Indexing

**Part II.** Introduction to NumPy

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Select **arbitrary** elements (not slices) by **integer arrays** or fancy combinations.

## 1D fancy index
```python
a[[2, 0, 2]]           # shape (3,)
```

## 2D paired fancy index
```python
rows = [0, 1, 2]
cols = [2, 1, 0]
a[rows, cols]          # picks (0,2), (1,1), (2,0) — NOT a submatrix
```

## Mixed indexing
Mixing slices and fancy indexing can give **non-intuitive** shapes — test with small arrays.

## Assignment

```python
a[[0, 0], [1, 1]] = 4 # repeated indices: last write wins (undefined behavior feeling — be careful)
```

## Binning with `searchsorted`
Sort data, use `np.searchsorted` for bucket edges, or `np.add.at` for histogram-like updates without huge temporaries.

## Random rows
```python
idx = np.random.choice(n_rows, size=k, replace=False)
sample = X[idx]
```

## Gotchas
Fancy indexing often **copies** data; slicing often **views**. Performance and mutation side effects differ.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
