# Chapter 6. Computation on NumPy Arrays: Universal Functions

**Part II.** Introduction to NumPy

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Replace Python `for` loops over arrays with **ufuncs** (universal functions): elementwise C/Fortran-speed operations.

## What is a ufunc?
A function that applies to each element (or pairs) with **broadcasting**, e.g. `np.add`, `np.sin`, `x + y`.

## Why faster
Loop runs in **compiled** code over contiguous memory instead of per-element Python overhead.

## Common ufuncs
```python
np.add(a, b); a + b
np.multiply(a, b); a * b
np.power(a, 2)
np.sqrt, np.exp, np.log, np.log10
np.sin, np.cos, np.tan
np.abs
```

## Reduce / accumulate / outer
```python
np.add.reduce(x)          # sum
np.add.accumulate(x)      # cumulative sum
np.multiply.outer(x, y)   # all pairs i,j -> x[i]*y[j]
```

## `out=` parameter
Write into existing array to **avoid** allocating a new array:
```python
y = np.empty_like(x)
np.multiply(x, 2, out=y)
```

## Gotchas
- Ufuncs expect **array-like** inputs; Python lists get coerced (extra copy cost).
- Integer division: `//` vs `/` — in NumPy 2 / Python 3, `/` is true divide for arrays.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
