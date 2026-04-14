# Chapter 42. In Depth: Linear Regression

**Part V.** Machine Learning

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Linear models for regression + classification; extend with **feature bases** and **regularization**.

## Plain regression
`LinearRegression` minimizes MSE (closed form / SGD variants internally).

## Nonlinear via bases
```python
from sklearn.preprocessing import PolynomialFeatures
poly = PolynomialFeatures(degree=3)
X2 = poly.fit_transform(X)
```

## Regularization
- **Ridge** `Ridge(alpha=...)` L2 — shrink coefficients.
- **Lasso** `Lasso(alpha=...)` L1 — sparsity (feature selection).
- **ElasticNet** mixes both.

## When to use
High-dimensional, correlated features → start with **Ridge**; need sparse model → **Lasso**.

## Gotchas
**Scale** features when using penalty — coefficients are not comparable across raw scales.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
