# Chapter 26. Simple Line Plots

**Part IV.** Visualization with Matplotlib

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Line plots: colors, line styles, limits, labels, legends.

```python
ax.plot(x, y, '-g', label='sin')
ax.plot(x, z, '--b', label='cos')
ax.set_xlim(0,10)
ax.set(xlabel='t', ylabel='y', title='Signals')
ax.legend()
```

## Format strings
`'[color][marker][line]'` e.g. `'ro--'` red circle dashed.

## Log scales
`ax.set_xscale('log')`

## Gotchas
**Repeated `plot`** on same axes overlays; create new axes/subplots for separate panels.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
