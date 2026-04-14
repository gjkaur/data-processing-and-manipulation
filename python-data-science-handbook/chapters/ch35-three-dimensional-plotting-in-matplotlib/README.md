# Chapter 35. Three-Dimensional Plotting in Matplotlib

**Part IV.** Visualization with Matplotlib

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
3D lines, surfaces, contours — `mplot3d` toolkit.

```python
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401 — registers 3d
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(X, Y, Z, cmap='viridis', edgecolor='none')
```

## View

```python
ax.view_init(elev=20, azim=40)
```

## Gotchas
3D rendering is **not** as feature-rich as dedicated 3D tools; z-order can look odd for overlays.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
