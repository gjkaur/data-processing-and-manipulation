# Chapter 38. Introducing Scikit-Learn

**Part V.** Machine Learning

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Use sklearn's **Estimator** pattern consistently.

## Data layout
- `X` shape `(n_samples, n_features)` — float or int matrices.
- `y` shape `(n_samples,)` for single-output supervised.

## Core methods
| Method | Typical use |
|--------|-------------|
| `fit(X, y)` | Train supervised |
| `fit(X)` | Train unsupervised |
| `predict(X)` | Class/reg labels |
| `transform(X)` | Feature projection |
| `predict_proba` | Class probabilities |
| `score(X, y)` | default metric |

## Convenience
`fit_transform` = `fit` + `transform` when supported.

## Train/test
```python
from sklearn.model_selection import train_test_split
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, stratify=y, random_state=0)
```

## Gotchas
Most algorithms expect **numeric** arrays — encode categoricals first.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
