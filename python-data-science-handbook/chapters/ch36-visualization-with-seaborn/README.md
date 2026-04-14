# Chapter 36. Visualization with Seaborn

**Part IV.** Visualization with Matplotlib

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Statistical plotting on **tidy** DataFrames with less boilerplate.

```python
import seaborn as sns
sns.histplot(data=df, x='x', hue='g', kde=True)
sns.scatterplot(data=df, x='x', y='y', hue='g', size='s')
sns.jointplot(data=df, x='x', y='y', kind='kde')
sns.pairplot(df, hue='class')
sns.catplot(data=df, x='day', y='value', hue='city', kind='box')
```

## Facets
`row=` / `col=` in `relplot`/`displot`/`catplot` for small multiples.

## Gotchas
Seaborn evolves — prefer **`histplot`/`displot`** over older `distplot` patterns.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
