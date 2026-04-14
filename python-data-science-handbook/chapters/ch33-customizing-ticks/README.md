# Chapter 33. Customizing Ticks

**Part IV.** Visualization with Matplotlib

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Control tick **density**, **format**, major/minor ticks.

```python
from matplotlib.ticker import MaxNLocator, FuncFormatter
ax.xaxis.set_major_locator(MaxNLocator(6))
ax.xaxis.set_major_formatter(FuncFormatter(lambda x, pos: f'{x:.2f}'))
```

## Minor ticks
`ax.xaxis.set_minor_locator(MultipleLocator(0.5))`

## Hide ticks/labels
`ax.tick_params(axis='both', which='both', labelbottom=False)`

## Gotchas
Date ticks: use **matplotlib.dates** formatters when axis is datetime.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
