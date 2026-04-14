# Chapter 44. In Depth: Decision Trees and Random Forests

**Part V.** Machine Learning

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
**Trees** for interpretable splits; **random forests** for stable, strong defaults.

## Decision tree
`DecisionTreeClassifier(max_depth=...)`
- Pros: handles nonlinearity, mixed types (after encoding), easy rules.
- Cons: **high variance** — deep trees overfit.

## Random forest
Bagging many trees with **feature subsampling** at each split:
```python
RandomForestClassifier(n_estimators=200, max_features='sqrt', random_state=0)
```

## Regression
`RandomForestRegressor` for continuous targets.

## Diagnostics
`feature_importances_` — **impurity-based** importance (biased toward high-cardinality features).

## Gotchas
Extrapolation beyond training range is poor (piecewise constant predictions).

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
