# Chapter 39. Hyperparameters and Model Validation

**Part V.** Machine Learning

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Estimate **generalization**: holdout, **k-fold CV**, **grid search**, and read **learning/validation curves**.

## Why holdout
Fitting on all data then scoring same data → **optimistic** bias.

## Cross-validation
```python
from sklearn.model_selection import cross_val_score, GridSearchCV
cross_val_score(model, X, y, cv=5)
GridSearchCV(pipe, param_grid, cv=5, scoring='f1_macro')
```

## Bias–variance intuition
- **High bias** — too simple, underfits train & val.
- **High variance** — fits train, poor val (overfit).

## Learning curves
Plot score vs **training size** — tells if more data helps.

## Validation curves
Plot score vs **one hyperparameter** — see under/overfitting regions.

## Gotchas
**Data leakage** — any step using test stats (impute/scale on full dataset) invalidates estimates. Use **Pipeline**.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
