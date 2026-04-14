# Chapter 37. What Is Machine Learning?

**Part V.** Machine Learning

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Map problems to **supervised** vs **unsupervised** learning and recognize canonical tasks.

## Supervised
Labeled training pairs `(x, y)`:
- **Classification** — discrete labels (spam/not, digit class).
- **Regression** — continuous targets (price, temperature).

## Unsupervised
Only `x`:
- **Clustering** — partition into groups (customer segments).
- **Dimensionality reduction** — compress or visualize (PCA, embeddings).
- **Density estimation** — model `p(x)`.

## Practical framing
Define **metric** (accuracy, RMSE, log-loss), **baseline**, and **validation** before fancy models.

## Gotchas
"More features" without regularization/validation often **hurts** generalization.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
