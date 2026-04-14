# Chapter 27. Simple Scatter Plots

**Part IV.** Visualization with Matplotlib

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Scatter plots, marker size/color, error bars, filled uncertainty bands.

```python
ax.scatter(x, y, c=z, s=area, cmap='viridis', alpha=0.7)
ax.errorbar(x, y, yerr=e, fmt='o')
ax.fill_between(x, y - dy, y + dy, alpha=0.3)
```

## `plot` vs `scatter`
- `plot(..., 'o')` faster for **huge** uniform markers.
- `scatter` gives **per-point** color/size control.

## Color mapping
Pass `c=` numeric array + `cmap`; add `plt.colorbar`.

## Gotchas
Marker size units are **points^2** in scatter (`s=`).

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
