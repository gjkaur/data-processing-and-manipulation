# Chapter 40. Feature Engineering

**Part V.** Machine Learning

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Turn raw fields into numeric **feature matrices** sklearn can consume.

## Categoricals
`OneHotEncoder(handle_unknown='ignore')`, `OrdinalEncoder` when order matters.

## Text
`CountVectorizer`, `TfidfVectorizer` → sparse word counts.

## Images
Flatten pixels, or extract **HOG/SIFT**, or use deep embeddings (outside classic chapter scope).

## Derived
Polynomials, interactions, log transforms — domain knowledge.

## Missing values
`SimpleImputer(strategy='median')` inside **Pipeline**.

## Mixed columns
`ColumnTransformer([('num', num_pipe, num_cols), ('cat', cat_pipe, cat_cols)])`

## Gotchas
Fit transformers on **train only**, then `transform` test — encode in Pipeline.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
