# Chapter 4. Understanding Data Types in Python

**Part II.** Introduction to NumPy

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Understand why **Python lists** and **NumPy arrays** behave differently: memory layout, speed, and dtypes.

## Python `int` vs NumPy integers
- Python `int` is **arbitrary precision** (objects in CPython).
- NumPy `int32`, `int64`, etc. are **fixed width** → fast vectorized math, predictable overflow.

## Python `list` vs `ndarray`
| | `list` | `ndarray` |
|---|--------|-----------|
| Storage | Pointers to boxed Python objects | Homogeneous, contiguous (usually) block |
| Speed | Slow math loops | C-speed loops via ufuncs |
| Types | Heterogeneous | One `dtype` (or structured dtype) |

## Creating arrays
```python
np.array([1, 2, 3], dtype=np.float32)
np.zeros((3, 4)); np.ones(5); np.full((2, 2), 7)
np.arange(0, 10, 2)           # like range; float step ok but beware precision
np.linspace(0, 1, 11)         # inclusive endpoints by count
```

## Dtype reference (common)
`bool`, `int8`-`int64`, `uint8`-`uint64`, `float32`, `float64`, `complex64`, `complex128`.

## Gotchas
- `np.array([1, 2, 3])` picks a dtype that fits all inputs (often `int64` or `float64`).
- Mixing Python scalars and arrays in tight loops defeats NumPy — stay vectorized.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
