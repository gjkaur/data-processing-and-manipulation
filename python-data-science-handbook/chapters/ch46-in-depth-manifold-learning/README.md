# Chapter 46. In Depth: Manifold Learning

**Part V.** Machine Learning

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
**Nonlinear embeddings** that preserve **local** geometry (ISOMAP, LLE, etc.).

## vs PCA
PCA preserves **global** variance directions; manifolds preserve **neighborhoods** when data lies on curved surface.

## MDS
Tries to preserve **pairwise distances** in low-D — can distort when intrinsic dim is low but embedding is 2D.

## Practical workflow
Often **start with PCA** for speed, then manifold on a **subset** for visualization.

## Gotchas
Many methods are **O(n²)** or worse — not for million-point datasets without approximation/hacks.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
