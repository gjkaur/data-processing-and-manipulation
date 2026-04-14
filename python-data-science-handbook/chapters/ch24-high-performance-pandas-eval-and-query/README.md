# Chapter 24. High-Performance Pandas: eval and query

**Part III.** Data Manipulation with Pandas

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Speed up big expressions with **numexpr**-backed `eval` / `query` (less Python overhead, sometimes less memory).

```python
pd.eval('df.a + df.b * df.c', local_dict={'df': df})
df.eval('ratio = a / b', inplace=True)
df.query('a > 0 and b < c')
```

## When it helps
Many columns, large rows, compound arithmetic — profile first.

## Limitations
Not every Python function is available inside expr strings; stick to supported ops.

## Gotchas
String column logic in `query` may need backticks for column names with spaces.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
