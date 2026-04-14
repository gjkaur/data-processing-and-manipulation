# Chapter 5. The Basics of NumPy Arrays

**Part II.** Introduction to NumPy

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Index, slice, reshape, join, and split arrays **without silent copies** when you expect views.

## Key attributes
```python
arr.shape      # tuple of lengths per axis
arr.ndim       # number of axes
arr.size       # total elements
arr.dtype      # element type
arr.strides    # bytes to step along each dimension (advanced)
```

## Indexing rules (basics)
- **Integer index:** `arr[i]` lowers dimension (1D) or picks row (2D).
- **Slice:** `start:stop:step` — **view** of original data in simple cases.
- **Boolean mask:** `arr[mask]` — generally **copy** semantics for the selected elements.

## Reshape
```python
arr.reshape(3, 4) # total size must match
arr.reshape(3, -1)     # -1 infers that dimension
arr[np.newaxis, :]     # shape (1, n) — prepend axis
```

## Stack / split
```python
np.concatenate([a, b], axis=0)
np.vstack([a, b])             # like row stack for 2D+
np.hstack([a, b])
np.split(a, [3, 5], axis=0)
```

## Copies vs views
- Slicing often returns a **view**; changing the view changes the parent.
- Fancy indexing / boolean indexing often yields **copies**.
- If unsure: `arr.copy()` before mutating.

## Gotchas
- `arr.reshape(...)` returns view when possible, but not always — treat reshape as "maybe view".
- `a = b[:]` still shares memory with `b`; use `.copy()` for independence.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
