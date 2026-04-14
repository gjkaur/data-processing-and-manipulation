# Chapter 34. Customizing Matplotlib: Configurations and Stylesheets

**Part IV.** Visualization with Matplotlib

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Set defaults once (**rcParams**), swap **stylesheets**, keep figures consistent.

```python
plt.rcParams['figure.dpi'] = 120
plt.rcParams['font.size'] = 12
with plt.style.context('ggplot'):
    ...
```

## Stylesheets
`plt.style.available` — try `seaborn-v0_8`, `fivethirtyeight`, `dark_background`.

## Project hygiene
Check a small `mplstyle` or `rcParams` block into repo for reproducible plots.

## Gotchas
rcParams are **global** — `style.context` is safest for temporary experiments.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
