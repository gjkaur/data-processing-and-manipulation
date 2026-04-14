# Chapter 8. Computation on Arrays: Broadcasting

**Part II.** Introduction to NumPy

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Do arithmetic on arrays of **different shapes** without manual loops, using **broadcasting** rules.

## Rules (NumPy)
Compare shapes **from the right**:
1. If sizes differ, dimension of size **1** can stretch to match.
2. If sizes differ and neither is 1 → **error**.

Examples:
- `(3, 1) + (1, 4)` → `(3, 4)`
- `(5,) + (10, 5)` → `(10, 5)` (row + vector)

## Centering / scaling
```python
X - X.mean(axis=0, keepdims=True)
X / X.std(axis=0, keepdims=True)
```

## Meshgrid for surfaces
```python
x = np.linspace(-2, 2, 100)
y = np.linspace(-2, 2, 100)
X, Y = np.meshgrid(x, y)
Z = np.sin(X**2 + Y**2)
```

## Gotchas
- A length-`n` vector **does not** automatically broadcast as a column vs row unless shapes align; use `reshape(n, 1)` or `[:, None]`.
- Broadcasting is **virtual** (no huge temp) for many ops — memory efficient.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
