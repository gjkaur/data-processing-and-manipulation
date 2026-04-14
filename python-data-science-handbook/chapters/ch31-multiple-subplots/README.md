# Chapter 31. Multiple Subplots

**Part IV.** Visualization with Matplotlib

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Multiple panels: regular grids, shared axes, complex **GridSpec** layouts.

```python
fig, axes = plt.subplots(2, 3, figsize=(10, 6), sharex=True, sharey='row')
for ax in axes.flat:
    ax.plot(...)
```

## `GridSpec`
```python
from matplotlib.gridspec import GridSpec
gs = GridSpec(3, 3)
ax1 = fig.add_subplot(gs[0, :])
```

## Layout engines
`fig.tight_layout()` or `constrained_layout=True` in `subplots`.

## Gotchas
**Shared axes** can hide tick labels — call `fig.align_labels()` for neatness.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
