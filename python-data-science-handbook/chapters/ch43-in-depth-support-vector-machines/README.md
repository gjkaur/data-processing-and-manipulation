# Chapter 43. In Depth: Support Vector Machines

**Part V.** Machine Learning

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
**Max-margin** classifiers; kernels for **nonlinear** boundaries.

## Linear SVM

`LinearSVC`, `SGDClassifier(loss='hinge')` for large data.

## Kernel SVM
`SVC(kernel='rbf', C=1.0, gamma='scale')`
- **`C`** — tradeoff margin vs violations (high C → harder margin, risk overfit).
- **`gamma`** — RBF width (high gamma → more local wiggles).

## Why scale

SVM is sensitive to feature scales — use **`StandardScaler` in Pipeline**.

## Nu-SVM / novelty
`NuSVC`, `OneClassSVM` for other formulations.

## Gotchas
Training cost grows with data — for huge `n`, try linear approximations or other models.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
