# Chapter 11. Sorting Arrays

**Part II.** Introduction to NumPy

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Sort data, recover **order** (argsort), and get **top-k** without full sort when possible.

## Sort

```python
np.sort(a)             # returns sorted copy
a.sort()               # in-place
np.sort(a, axis=1)     # sort each row
```

## Argsort / indirect sort
```python
idx = np.argsort(a)
a[idx]                 # sorted a
```

## Partition (partial)
```python
np.partition(a, 3)     # puts k-th smallest in place; not fully sorted
np.argpartition(a, 3) # indices for partial order
```

## k-nearest neighbors sketch
For each point, sort distances or use `argpartition` for **k smallest** without sorting all.

## Gotchas
- Sorting **strings** uses lexicographic order; mixed types → object arrays (slow).
- Stable sort available via `kind='stable'` when order of equals matters.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
