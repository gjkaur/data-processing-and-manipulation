# Chapter 49. In Depth: Kernel Density Estimation

**Part V.** Machine Learning

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Estimate smooth **density** `p_hat(x)` from samples via kernel smoothing.

```python
from sklearn.neighbors import KernelDensity
kde = KernelDensity(bandwidth=0.5, kernel='gaussian')
kde.fit(X)
logp = kde.score_samples(grid)
```

## Bandwidth
Too small → spiky; too large → oversmoothed. Tune with **cross-validated log-likelihood**.

## Curse of dimensionality
KDE works best in **low-D**; high-D needs huge data or different models.

## Generative classification (book)
Estimate `p(x|y)` per class via KDE → Bayes rule (competes with Naive Bayes assumptions differently).

## Gotchas
`score_samples` returns **log** density.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
