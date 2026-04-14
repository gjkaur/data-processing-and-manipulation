# Chapter 48. In Depth: Gaussian Mixture Models

**Part V.** Machine Learning

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
**Soft clustering** via mixture of Gaussians; also **generative** model of data.

```python
from sklearn.mixture import GaussianMixture
gmm = GaussianMixture(n_components=3, covariance_type='full')
gmm.fit(X)
resp = gmm.predict_proba(X)
samples = gmm.sample(100)
```

## Covariance types
`full` vs `diag` vs `spherical` — trade flexibility vs parameters/data needs.

## Model selection
**AIC/BIC** or held-out log-likelihood to pick component count.

## vs k-means
GMM allows **elliptical** clusters and **probabilistic** membership.

## Gotchas
Singular covariances if components collapse — regularization / simpler cov types help.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
