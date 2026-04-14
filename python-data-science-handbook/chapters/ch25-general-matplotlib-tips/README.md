# Chapter 25. General Matplotlib Tips

**Part IV.** Visualization with Matplotlib

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Import matplotlib, pick **OO vs pyplot**, save figures, and display in notebooks/scripts.

```python
import matplotlib.pyplot as plt
plt.style.use('seaborn-v0_8-whitegrid')
fig, ax = plt.subplots(figsize=(8, 4))
```

## Two interfaces
- **Pyplot:** `plt.plot` — implicit current axes (quick).
- **OO:** `ax.plot` — explicit `Figure`, `Axes` (scales to complex layouts).

## Show vs save
- Script: `plt.show()` at end (blocking).
- Notebook: often auto-display; still use `plt.savefig(..., dpi=300, bbox_inches='tight')` for files.

## Backends
`%matplotlib inline` (static) vs `widget`/`ipympl` (interactive).

## Gotchas
Call **`savefig` before `show`** in some backends or you get blank files.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
