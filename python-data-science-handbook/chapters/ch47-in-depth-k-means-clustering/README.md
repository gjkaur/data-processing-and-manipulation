# Chapter 47. In Depth: k-Means Clustering

**Part V.** Machine Learning

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Partition points into **k** clusters by alternating assignment and centroid updates.

```python
from sklearn.cluster import KMeans
km = KMeans(n_clusters=8, n_init='auto', random_state=0)
labels = km.fit_predict(X)
centers = km.cluster_centers_
```

## Choosing k
Elbow on inertia, **silhouette**, domain meaning; try multiple `random_state` / `n_init`.

## Limitations
Assumes **spherical** clusters similar size; struggles with elongated/overlapping groups.

## Use cases
Vector quantization (color reduction), pre-clustering for faster processing.

## Gotchas
**Scale** features — distance-based clustering is scale-sensitive.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
