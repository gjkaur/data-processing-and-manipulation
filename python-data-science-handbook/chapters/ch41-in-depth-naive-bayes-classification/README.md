# Chapter 41. In Depth: Naive Bayes Classification

**Part V.** Machine Learning

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Fast **probabilistic** classifiers via Bayes rule + conditional independence (**naive** assumption).

## Models
- `GaussianNB` — continuous features (Gaussian per class/feature).
- `MultinomialNB` — counts (text bags).
- `BernoulliNB` — binary features.

## Decision rule
Pick class maximizing posterior proportional to `P(y)` times the product over features `i` of `P(x_i | y)` (implement in log domain in practice).

## Strengths
Very fast training/inference; strong **text** baseline with `TfidfVectorizer`.

## Weaknesses
Correlation between features violates assumption — may underperform vs discriminative models.

## Gotchas
**Calibrate** probabilities if you need reliable `predict_proba` for ranking/thresholds.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
