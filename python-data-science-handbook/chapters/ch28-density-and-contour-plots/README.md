# Chapter 28. Density and Contour Plots

**Part IV.** Visualization with Matplotlib

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Contour/imshow for 2D fields; histograms for 1D/2D density.

```python
X, Y = np.meshgrid(x, y)
Z = f(X, Y)
ax.contour(X, Y, Z, levels=10)
ax.contourf(X, Y, Z, levels=20)
ax.imshow(img, extent=[xmin, xmax, ymin, ymax], origin='lower')
ax.hist(vals, bins=30, density=True)
ax.hist2d(x, y, bins=40)
```

## Choosing `imshow` vs `contour`
Raster images / grids → `imshow`; smooth functions → `contourf`.

## KDE
For smooth density from samples, pair with `scipy.stats.gaussian_kde` or seaborn.

## Gotchas
`imshow` **aspect** and `origin='upper'` defaults can flip vertical orientation vs math plots.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
