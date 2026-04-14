# Chapter 30. Customizing Colorbars

**Part IV.** Visualization with Matplotlib

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Attach and tune **colorbars** for scalar mappables (scatter, contourf, imshow).

```python
m = ax.scatter(x, y, c=z, cmap='plasma')
plt.colorbar(m, ax=ax, extend='both')
```

## Colormap choice
- **Sequential** magnitude → `viridis`, `plasma`
- **Diverging** around 0 → `coolwarm`, `RdBu`
- **Categorical** labels → `tab10` etc.

## Discrete norms
`BoundaryNorm` + `ListedColormap` for stepped colors.

## Gotchas
Perceptually uniform cmaps reduce misread of intensity — avoid **jet** for quantitative work.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
