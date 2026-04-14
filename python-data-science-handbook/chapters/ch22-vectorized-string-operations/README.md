# Chapter 22. Vectorized String Operations

**Part III.** Data Manipulation with Pandas

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

## Goal
Vectorized **string** ops on Series/Index via `.str` accessor (no Python loops).

```python
s.str.lower()
s.str.contains(r'\d+', regex=True, na=False)
s.str.split(',').str[0]
s.str.replace('old', 'new', regex=False)
s.str.extract(r'(\d{4})-(\d{2})')
```

## Missing
Most `.str` methods propagate NaN; set `na=False` in `contains` etc. when needed.

## Performance
Heavy regex on millions of rows — consider **compiled** patterns or `pyarrow` strings.

## Gotchas
`object` dtype strings are slower than **string[pyarrow]** / nullable `string` dtype.

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
