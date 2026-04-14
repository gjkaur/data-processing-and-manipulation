# Chapter 45. In Depth: Principal Component Analysis

**Part V.** Machine Learning

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
**PCA** — orthogonal directions of maximum variance; use for compression, viz, denoising.

```python
from sklearn.decomposition import PCA
pca = PCA(n_components=50)
Z = pca.fit_transform(X)
pca.explained_variance_ratio_.sum()
```

## Choosing k
Cumulative variance threshold (e.g. 95%) or **elbow** in spectrum.

## Whitening
`whiten=True` → unit variance components (sometimes helps downstream models).

## Interpretation
Components are **linear** mixes — nonlinear structure may need other methods.

## Gotchas
Scale features if units differ — otherwise large-scale columns dominate variance.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
