# Chapter 32. Text and Annotation

**Part IV.** Visualization with Matplotlib

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Text labels and **annotations** with arrows tying commentary to data features.

```python
ax.text(0.5, 0.9, 'title note', transform=ax.transAxes, ha='center')
ax.annotate('peak', xy=(x0, y0), xytext=(x0+1, y0+1),
            arrowprops=dict(arrowstyle='->', color='gray'))
```

## Transforms
- `transData` — data coords
- `transAxes` — 0..1 relative to axes box
- `transFigure` — relative to whole figure

## Gotchas
Annotations in **axes coords** survive zoom better for layout elements than data coords.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
