# Chapter 29. Customizing Plot Legends

**Part IV.** Visualization with Matplotlib

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Legends that reflect **what** is plotted, with placement that does not hide data.

```python
ax.plot(x, y, label='data')
ax.legend(loc='upper left', frameon=False, ncol=2)
leg = ax.legend(handles=[...], labels=[...])
```

## Custom handles
Use **proxy artists** (Line2D, Patch) when combining complex styles.

## Multiple legends
```python
leg1 = ax.legend(loc='upper right')
ax.add_artist(leg1)
ax.legend(loc='lower right')
```

## Gotchas
Legend reads **`label=`** on artists; forgetting labels → empty legend entries.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
