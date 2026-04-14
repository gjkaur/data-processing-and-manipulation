"""Long-form markdown bodies for PDSH chapter READMEs (stand-alone study notes)."""

from __future__ import annotations

# r""" avoids accidental escape issues in Windows paths or regex examples.
CHAPTER_DETAIL: dict[int, str] = {
    1: r"""
## Goal

Use **IPython** and **Jupyter** as a fast feedback loop: run code, inspect objects, and read docs without leaving the session.

## Three ways to work
| Tool | Best for |
|------|-----------|
| `ipython` | Terminal REPL, quick experiments, `%run` scripts |
| `jupyter notebook` / `lab` | Narrative + plots + prose in `.ipynb` files |
| Plain `python script.py` | Production runs (no magics unless you add them) |

## Introspection
| Syntax | What it does |
|--------|----------------|
| `obj?` | Docstring + type line (pager in terminal) |
| `obj??` | Tries to show **source** (functions, not builtins) |
| `*` in name | `np.*cos*?` then Tab lists matching names |

## Tab completion
Works on: module attributes, object methods, and file paths inside string literals. Use it to discover APIs instead of memorizing.

## Shell keyboard (IPython)
| Keys | Action |
|------|--------|
| `Ctrl+A` / `Ctrl+E` | Start / end of line |
| `Ctrl+K` | Kill to end of line |
| `Ctrl+U` | Kill whole line |
| `Ctrl+L` | Clear screen |
| `Ctrl+R` | Reverse search history |

## Jupyter essentials
- **Modes:** *Command* (blue border, `Esc`) vs *Edit* (green border, `Enter`).
- **Run cell:** `Shift+Enter` (run + move); `Ctrl+Enter` (run, stay).
- **Cell types:** Code vs Markdown (document with headings, LaTeX, images).
- **Kernel:** Restart when imports/state get messy; "Restart & Run All" for a clean pass.

## Output
Last expression in a cell is **displayed** (rich repr in Jupyter). End line with `;` to suppress that display.

## When you still need the book

Magics, kernel backends, and notebook extensions evolve; the book explains the *why* behind the workflow.
""",
    2: r"""
## Goal
Use **IPython magics** and shell integration so one session can time code, profile, load scripts, and shell out.

## Line vs cell magics
- **Line:** `%timeit len(x)` — applies to one line.
- **Cell:** `%%timeit` on first line, body is timed as a block.

## Running and timing
```python
%run myscript.py          # executes in interactive namespace (see script's globals)
%timeit np.dot(a, b)      # many runs, reports mean ± std (good for micro-benchmarks)
%time sum(x)              # wall-clock once; %%time for whole cell
%%prun                    # profile statements in cell (where time goes)
```

## History and outputs
- `In[11]`, `Out[11]` — session log (notebook + IPython).
- `_`, `__`, `___` — last three outputs; `_5` or `Out[5]` — specific cell output.
- `;` at end — hide last value display.

## Shell from IPython
```python
!ls                      # run shell command
files = !ls *.csv        # capture stdout lines as list-like
!!echo hi                # capture (IPython-specific pattern)
```

## Gotchas
- `%run` can **clobber** names in your namespace; use fresh cells or namespaces for big scripts.
- `%timeit` sets up the statement specially; not identical to production timing for huge allocations.
- Magics are **IPython/Jupyter**, not standard Python — scripts run with `python` ignore them unless using IPython embed.

## When you still need the book

Full magic list (`%lsmagic`), debugging magics, and shell variable passing nuances.
""",
    3: r"""
## Goal
When code is wrong or slow, control **tracebacks**, enter **debuggers**, and measure **time** and **memory** scientifically.

## Exception modes
```python
%xmode Plain      # minimal
%xmode Context    # default-ish: locals at error site
%xmode Verbose    # full stack + more context
```
After an error, **`%debug`** drops into `pdb` post-mortem at the failing frame (inspect variables, `up`/`down` stack).

## Interactive debugging (pdb cheatsheet)
| Command | Meaning |
|---------|---------|
| `p var` | Print |
| `n` | Next line |
| `s` | Step into |
| `c` | Continue |
| `l` | List source |
| `q` | Quit debugger |

## Profiling
- **`%prun`** — which **functions** cost time (cumulative).
- **Line profiler** — `pip install line_profiler`, `%load_ext line_profiler`, then `%lprun -f myfunc myfunc(x)`.
- **Memory** — `memory_profiler` extension, `%memit expr`, `%mprun` for line memory.

## Mental model
1. **Make it correct** (`%debug`, `%xmode`).
2. **Make it fast enough** (`%timeit` to compare ideas, `%prun` / `%lprun` to find hotspots).
3. **Watch memory** when arrays grow (`%memit`, `%mprun`).

## Gotchas
Profiling **changes** timings slightly; always compare approaches on the same machine/load.
""",
    4: r"""
## Goal
Understand why **Python lists** and **NumPy arrays** behave differently: memory layout, speed, and dtypes.

## Python `int` vs NumPy integers
- Python `int` is **arbitrary precision** (objects in CPython).
- NumPy `int32`, `int64`, etc. are **fixed width** → fast vectorized math, predictable overflow.

## Python `list` vs `ndarray`
| | `list` | `ndarray` |
|---|--------|-----------|
| Storage | Pointers to boxed Python objects | Homogeneous, contiguous (usually) block |
| Speed | Slow math loops | C-speed loops via ufuncs |
| Types | Heterogeneous | One `dtype` (or structured dtype) |

## Creating arrays
```python
np.array([1, 2, 3], dtype=np.float32)
np.zeros((3, 4)); np.ones(5); np.full((2, 2), 7)
np.arange(0, 10, 2)           # like range; float step ok but beware precision
np.linspace(0, 1, 11)         # inclusive endpoints by count
```

## Dtype reference (common)
`bool`, `int8`-`int64`, `uint8`-`uint64`, `float32`, `float64`, `complex64`, `complex128`.

## Gotchas
- `np.array([1, 2, 3])` picks a dtype that fits all inputs (often `int64` or `float64`).
- Mixing Python scalars and arrays in tight loops defeats NumPy — stay vectorized.
""",
    5: r"""
## Goal
Index, slice, reshape, join, and split arrays **without silent copies** when you expect views.

## Key attributes
```python
arr.shape      # tuple of lengths per axis
arr.ndim       # number of axes
arr.size       # total elements
arr.dtype      # element type
arr.strides    # bytes to step along each dimension (advanced)
```

## Indexing rules (basics)
- **Integer index:** `arr[i]` lowers dimension (1D) or picks row (2D).
- **Slice:** `start:stop:step` — **view** of original data in simple cases.
- **Boolean mask:** `arr[mask]` — generally **copy** semantics for the selected elements.

## Reshape
```python
arr.reshape(3, 4) # total size must match
arr.reshape(3, -1)     # -1 infers that dimension
arr[np.newaxis, :]     # shape (1, n) — prepend axis
```

## Stack / split
```python
np.concatenate([a, b], axis=0)
np.vstack([a, b])             # like row stack for 2D+
np.hstack([a, b])
np.split(a, [3, 5], axis=0)
```

## Copies vs views
- Slicing often returns a **view**; changing the view changes the parent.
- Fancy indexing / boolean indexing often yields **copies**.
- If unsure: `arr.copy()` before mutating.

## Gotchas
- `arr.reshape(...)` returns view when possible, but not always — treat reshape as "maybe view".
- `a = b[:]` still shares memory with `b`; use `.copy()` for independence.
""",
    6: r"""
## Goal
Replace Python `for` loops over arrays with **ufuncs** (universal functions): elementwise C/Fortran-speed operations.

## What is a ufunc?
A function that applies to each element (or pairs) with **broadcasting**, e.g. `np.add`, `np.sin`, `x + y`.

## Why faster
Loop runs in **compiled** code over contiguous memory instead of per-element Python overhead.

## Common ufuncs
```python
np.add(a, b); a + b
np.multiply(a, b); a * b
np.power(a, 2)
np.sqrt, np.exp, np.log, np.log10
np.sin, np.cos, np.tan
np.abs
```

## Reduce / accumulate / outer
```python
np.add.reduce(x)          # sum
np.add.accumulate(x)      # cumulative sum
np.multiply.outer(x, y)   # all pairs i,j -> x[i]*y[j]
```

## `out=` parameter
Write into existing array to **avoid** allocating a new array:
```python
y = np.empty_like(x)
np.multiply(x, 2, out=y)
```

## Gotchas
- Ufuncs expect **array-like** inputs; Python lists get coerced (extra copy cost).
- Integer division: `//` vs `/` — in NumPy 2 / Python 3, `/` is true divide for arrays.
""",
    7: r"""
## Goal
Summarize data along axes: sums, means, min/max, and **NaN-safe** variants.

## Axis mental model

For 2D `arr` with shape `(rows, cols)`:
- `axis=0` — collapse **rows** → result has one value per column.
- `axis=1` — collapse **columns** → one value per row.

```python
np.sum(arr, axis=0, keepdims=True)   # shape (1, cols) for later broadcasting
```

## Common reductions
`np.sum`, `np.prod`, `np.mean`, `np.std`, `np.var`, `np.min`, `np.max`, `np.argmin`, `np.argmax`, `np.median`.

## NaNs
If data can contain `np.nan`, use **`np.nansum`**, `np.nanmean`, `np.nanmin`, ... or clean first.

## Boolean reductions
```python
np.any(mask, axis=1)
np.all(mask, axis=1)
```

## Example: column demean
```python
X - X.mean(axis=0, keepdims=True)
```

## Gotchas
- Default `axis=None` reduces **whole array** to one scalar.
- `median` may copy/sort internally — slower than `mean` on huge arrays.
""",
    8: r"""
## Goal
Do arithmetic on arrays of **different shapes** without manual loops, using **broadcasting** rules.

## Rules (NumPy)
Compare shapes **from the right**:
1. If sizes differ, dimension of size **1** can stretch to match.
2. If sizes differ and neither is 1 → **error**.

Examples:
- `(3, 1) + (1, 4)` → `(3, 4)`
- `(5,) + (10, 5)` → `(10, 5)` (row + vector)

## Centering / scaling
```python
X - X.mean(axis=0, keepdims=True)
X / X.std(axis=0, keepdims=True)
```

## Meshgrid for surfaces
```python
x = np.linspace(-2, 2, 100)
y = np.linspace(-2, 2, 100)
X, Y = np.meshgrid(x, y)
Z = np.sin(X**2 + Y**2)
```

## Gotchas
- A length-`n` vector **does not** automatically broadcast as a column vs row unless shapes align; use `reshape(n, 1)` or `[:, None]`.
- Broadcasting is **virtual** (no huge temp) for many ops — memory efficient.
""",
    9: r"""
## Goal
Build **boolean masks**, combine them logically, and **filter** array elements by condition.

## Comparisons are ufuncs
`>`, `<`, `>=`, `<=`, `==`, `!=` return **boolean arrays** of the same shape.

## Counting True
```python
np.count_nonzero(x > 0)
np.sum(x > 0)          # True treated as 1
```

## Combine masks (elementwise)
Use **`&` `|` `~`**, not `and`/`or`:
```python
(x > 0) & (x < 10)
~np.isnan(a)
```

## Extract with mask
```python
x[mask] # 1D result of selected elements
```

## Chained comparisons (Python)
`0 < x < 10` works for **scalars**; for arrays use `(x > 0) & (x < 10)`.

## `np.where`
```python
np.where(cond, a, b)   # choose a or b elementwise
```

## Gotchas
- Operator precedence: `a > 0 & a < 10` is wrong — **parentheses** required.
- `x[x > 0] = 0` assigns via advanced indexing — works but understand copy/view behavior.
""",
    10: r"""
## Goal
Select **arbitrary** elements (not slices) by **integer arrays** or fancy combinations.

## 1D fancy index
```python
a[[2, 0, 2]]           # shape (3,)
```

## 2D paired fancy index
```python
rows = [0, 1, 2]
cols = [2, 1, 0]
a[rows, cols]          # picks (0,2), (1,1), (2,0) — NOT a submatrix
```

## Mixed indexing
Mixing slices and fancy indexing can give **non-intuitive** shapes — test with small arrays.

## Assignment

```python
a[[0, 0], [1, 1]] = 4 # repeated indices: last write wins (undefined behavior feeling — be careful)
```

## Binning with `searchsorted`
Sort data, use `np.searchsorted` for bucket edges, or `np.add.at` for histogram-like updates without huge temporaries.

## Random rows
```python
idx = np.random.choice(n_rows, size=k, replace=False)
sample = X[idx]
```

## Gotchas
Fancy indexing often **copies** data; slicing often **views**. Performance and mutation side effects differ.
""",
    11: r"""
## Goal
Sort data, recover **order** (argsort), and get **top-k** without full sort when possible.

## Sort

```python
np.sort(a)             # returns sorted copy
a.sort()               # in-place
np.sort(a, axis=1)     # sort each row
```

## Argsort / indirect sort
```python
idx = np.argsort(a)
a[idx]                 # sorted a
```

## Partition (partial)
```python
np.partition(a, 3)     # puts k-th smallest in place; not fully sorted
np.argpartition(a, 3) # indices for partial order
```

## k-nearest neighbors sketch
For each point, sort distances or use `argpartition` for **k smallest** without sorting all.

## Gotchas
- Sorting **strings** uses lexicographic order; mixed types → object arrays (slow).
- Stable sort available via `kind='stable'` when order of equals matters.
""",
    12: r"""
## Goal
Store **tabular** rows in one array using **structured dtypes** (named fields) before jumping to pandas.

## Define dtype
```python
dtype = [('x', 'f8'), ('y', 'f8'), ('id', 'i4')]
data = np.zeros(10, dtype=dtype)
data['x'] = ...
```

## Create from records
```python
np.array([(1., 2., 3)], dtype=dtype)
```

## Access

`data['x']` is often a **view** over that field column.

## When to prefer pandas
Joins, heterogeneous types, missing data, time series — **pandas** is usually simpler than `numpy.lib.recfunctions`.

## Gotchas
- Structured arrays are still **NumPy** — no index labels, limited SQL-like ops compared to DataFrames.
""",
    13: r"""
## Goal

Know the three pandas objects: **Series** (1D labeled), **DataFrame** (2D table), **Index** (axis labels).

## Series
```python
s = pd.Series({'a': 1, 'b': 2}, name='vals')
s.values   # ndarray backing
s.index    # Index object
```
Acts like **array + dict**: integer and label access both exist.

## DataFrame
```python
df = pd.DataFrame({'col_a': [1,2], 'col_b': [3,4]})
df.dtypes
df.columns
df.index
```
Think: ordered dict of **columns** (each column is a Series sharing the index).

## Index
Immutable, ordered (often); supports set-like ops for **alignment** (`union`, `intersection`).

## Construction shortcuts
`pd.read_csv`, `pd.read_excel`, `from_records`, `DataFrame(np_array, columns=...)`.

## Gotchas
- A single column `df['x']` is a **Series**; `df[['x']]` is a **DataFrame** with one column.
""",
    14: r"""
## Goal
Select rows/columns **predictably** using `loc` (labels), `iloc` (positions), and `[]` (context-dependent).

## Series selection
```python
s['row_label']     # label
s[0]               # position when index allows it — can be ambiguous; prefer loc/iloc
s.loc['a'] # always label
s.iloc[0]          # always position
```

## DataFrame `[]`
- `df['col']` — column by name.
- `df[boolean_mask]` — **row** filter by boolean Series aligned to index.

## `loc` — label slices (end **inclusive**)
```python
df.loc['a':'c', ['x','y']]
df.loc[df['x'] > 0, :]
```

## `iloc` — integer positions (end **exclusive**, Python-like)
```python
df.iloc[0:3, [0, 2]]
```

## Gotchas
- Chained indexing `df['a']['b']` can break assignment — use `.loc[row, col] =` in one shot.
- Duplicate index labels: `loc` may return **multiple** rows.
""",
    15: r"""
## Goal
Do arithmetic on Series/DataFrames when **indices (and columns) don't match** — pandas **aligns** first.

## Alignment rule
Operations line up on **shared index labels**; missing pairs become **NaN** unless you pass `fill_value`.

```python
s1 + s2
s1.add(s2, fill_value=0)
```

## DataFrames
Align on **both** index and columns. Outer join style for `+` etc.

## NumPy ufuncs
`np.exp(df)` preserves index/columns.

## Broadcasting a Series across columns
```python
df.subtract(df.mean(axis=1), axis=0)
```
`axis=` tells which axis to **match** against.

## Gotchas
- **Silently introduced NaNs** after alignment — inspect `isna()` when debugging pipelines.
- Mixed dtypes columns may upcast to `object` if you force incompatible ops.
""",
    16: r"""
## Goal
Represent and fix **missing** values: `NaN`, `None`, and pandas **nullable** dtypes.

## Sentinels
| Value | Typical meaning |
|-------|-----------------|
| `np.nan` | Missing float (propagates in math) |
| `None` | Often forces `object` dtype |
| `pd.NA` | Missing for nullable Int/string/bool |

## Detect
```python
df.isna() / df.notna()
```

## Drop / fill
```python
df.dropna(how='any', axis=0)
df.fillna(0)
df.fillna(method='ffill')  # or .ffill() in modern pandas
df.interpolate()
```

## Nullable dtypes
```python
s = pd.Series([1, None, 3], dtype='Int64')
```

## Gotchas
- `==` with `np.nan` is **False**; use `isna`.
- Groupby often **excludes** NaN keys by default — pass `dropna=False` if you need them.
""",
    17: r"""
## Goal
Use **MultiIndex** for higher-dimensional data in a 2D DataFrame (hierarchical rows/columns).

## Build
```python
pd.MultiIndex.from_product([['a','b'], [1,2]])
pd.MultiIndex.from_arrays([labels1, labels2])
```

## Index / slice
```python
df.loc['a'] # partial selection
df.loc[('a', 1), :]         # full tuple key
df.xs(1, level='sub')       # take one level value
```

## Stack / unstack
Move levels between index and columns — pivot-like without aggregation.

## Sort
`df.sort_index()` — many multi-index ops **require** sorted levels for performance/correctness.

## Gotchas
Unsorted multi-index can make slicing **slow** or raise `PerformanceWarning` — sort first.
""",
    18: r"""
## Goal
**Concatenate** tables along rows or columns; optional **hierarchical keys** for source id.

```python
pd.concat([df1, df2], axis=0, ignore_index=True)
pd.concat(parts, axis=0, keys=['2020','2021']) # adds index level
```

## Join semantics
`join='outer'` (union of index) vs `inner` (intersection).

## Duplicates
Concat does **not** dedupe index — check `df.index.duplicated()`.

## `append`
Removed in modern pandas — use **`concat`** on a list.

## Gotchas
Column sets: outer concat introduces **NaNs** for missing columns.
""",
    19: r"""
## Goal
**Database-style joins** on keys: inner/left/right/outer.

```python
pd.merge(left, right, on='key', how='left')
pd.merge(left, right, left_on='a', right_on='b')
pd.merge(left, right, left_index=True, right_index=True)
```

## Cardinality
- **One-to-one:** keys unique on both sides.
- **Many-to-one:** duplicates on left expand to match right's key rows.
- **Many-to-many:** Cartesian product per key — explosive row counts.

## Suffixes
`suffixes=('_x','_y')` when both frames have non-key columns with same name.

## Gotchas
Always validate **row counts** before/after merge; watch accidental many-to-many joins.
""",
    20: r"""
## Goal
**Split-apply-combine:** group rows by key, compute aggregates or transforms per group.

```python
g = df.groupby('region')
g['sales'].sum()
g.agg({'sales': ['sum','mean'], 'units': 'max'})
```

## `transform`
Same **shape** as original — z-score per group, fill group means, etc.
```python
df['z'] = df.groupby('g')['x'].transform(lambda s: (s - s.mean()) / s.std())
```

## `filter`
Keep/drop whole groups by predicate on group DataFrame.

## `apply`
General Python loop per group — **flexible, slow**; prefer built-ins when possible.

## Split keys
Multiple columns: `groupby(['a','b'])`, or callable/index array.

## Gotchas
**Categorical** groupby: `observed=False` includes unused categories — can surprise you.
""",
    21: r"""
## Goal
Build **Excel-style pivot tables**: aggregate a **values** column by row/column keys.

```python
df.pivot_table(values='sales', index='region', columns='quarter', aggfunc='sum', fill_value=0)
```

## Multiple stats
`aggfunc=[np.sum, np.mean]` or dict per values column.

## Margins
`margins=True` adds row/column subtotals.

## vs `pivot`
`pivot` is **no aggregation** (must be unique index pairs); `pivot_table` aggregates duplicates.

## Gotchas
Multi-index index/columns from lists: `index=['a','b']`.
""",
    22: r"""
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
""",
    23: r"""
## Goal
Parse timestamps, index by time, **resample**, roll, and shift — time series bread-and-butter.

## Parsing
```python
pd.to_datetime(['2020-01-01', '2020-02-01'])
pd.to_datetime(df['ts'], unit='s')
```

## Indexing
With `DatetimeIndex`: `ts['2015-01':'2015-03']` (inclusive string slices).

## Frequencies
`pd.date_range('2020-01-01', periods=48, freq='H')`

## Resample
```python
ts.resample('M').mean() # month end rollups (alias may vary by pandas version)
ts.rolling(7).mean()
ts.shift(1)
```

## Time zones
`tz_localize`, `tz_convert` — keep **aware** vs **naive** straight.

## Gotchas
**DST** jumps: parsing ambiguous local times needs `ambiguous=` / `nonexistent=` policies.
""",
    24: r"""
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
""",
    25: r"""
## Goal
Import matplotlib, pick **OO vs pyplot**, save figures, and display in notebooks/scripts.

```python
import matplotlib.pyplot as plt
plt.style.use('seaborn-v0_8-whitegrid')
fig, ax = plt.subplots(figsize=(8, 4))
```

## Two interfaces
- **Pyplot:** `plt.plot` — implicit current axes (quick).
- **OO:** `ax.plot` — explicit `Figure`, `Axes` (scales to complex layouts).

## Show vs save
- Script: `plt.show()` at end (blocking).
- Notebook: often auto-display; still use `plt.savefig(..., dpi=300, bbox_inches='tight')` for files.

## Backends
`%matplotlib inline` (static) vs `widget`/`ipympl` (interactive).

## Gotchas
Call **`savefig` before `show`** in some backends or you get blank files.
""",
    26: r"""
## Goal
Line plots: colors, line styles, limits, labels, legends.

```python
ax.plot(x, y, '-g', label='sin')
ax.plot(x, z, '--b', label='cos')
ax.set_xlim(0,10)
ax.set(xlabel='t', ylabel='y', title='Signals')
ax.legend()
```

## Format strings
`'[color][marker][line]'` e.g. `'ro--'` red circle dashed.

## Log scales
`ax.set_xscale('log')`

## Gotchas
**Repeated `plot`** on same axes overlays; create new axes/subplots for separate panels.
""",
    27: r"""
## Goal
Scatter plots, marker size/color, error bars, filled uncertainty bands.

```python
ax.scatter(x, y, c=z, s=area, cmap='viridis', alpha=0.7)
ax.errorbar(x, y, yerr=e, fmt='o')
ax.fill_between(x, y - dy, y + dy, alpha=0.3)
```

## `plot` vs `scatter`
- `plot(..., 'o')` faster for **huge** uniform markers.
- `scatter` gives **per-point** color/size control.

## Color mapping
Pass `c=` numeric array + `cmap`; add `plt.colorbar`.

## Gotchas
Marker size units are **points^2** in scatter (`s=`).
""",
    28: r"""
## Goal
Contour/imshow for 2D fields; histograms for 1D/2D density.

```python
X, Y = np.meshgrid(x, y)
Z = f(X, Y)
ax.contour(X, Y, Z, levels=10)
ax.contourf(X, Y, Z, levels=20)
ax.imshow(img, extent=[xmin, xmax, ymin, ymax], origin='lower')
ax.hist(vals, bins=30, density=True)
ax.hist2d(x, y, bins=40)
```

## Choosing `imshow` vs `contour`
Raster images / grids → `imshow`; smooth functions → `contourf`.

## KDE
For smooth density from samples, pair with `scipy.stats.gaussian_kde` or seaborn.

## Gotchas
`imshow` **aspect** and `origin='upper'` defaults can flip vertical orientation vs math plots.
""",
    29: r"""
## Goal
Legends that reflect **what** is plotted, with placement that does not hide data.

```python
ax.plot(x, y, label='data')
ax.legend(loc='upper left', frameon=False, ncol=2)
leg = ax.legend(handles=[...], labels=[...])
```

## Custom handles
Use **proxy artists** (Line2D, Patch) when combining complex styles.

## Multiple legends
```python
leg1 = ax.legend(loc='upper right')
ax.add_artist(leg1)
ax.legend(loc='lower right')
```

## Gotchas
Legend reads **`label=`** on artists; forgetting labels → empty legend entries.
""",
    30: r"""
## Goal
Attach and tune **colorbars** for scalar mappables (scatter, contourf, imshow).

```python
m = ax.scatter(x, y, c=z, cmap='plasma')
plt.colorbar(m, ax=ax, extend='both')
```

## Colormap choice
- **Sequential** magnitude → `viridis`, `plasma`
- **Diverging** around 0 → `coolwarm`, `RdBu`
- **Categorical** labels → `tab10` etc.

## Discrete norms
`BoundaryNorm` + `ListedColormap` for stepped colors.

## Gotchas
Perceptually uniform cmaps reduce misread of intensity — avoid **jet** for quantitative work.
""",
    31: r"""
## Goal
Multiple panels: regular grids, shared axes, complex **GridSpec** layouts.

```python
fig, axes = plt.subplots(2, 3, figsize=(10, 6), sharex=True, sharey='row')
for ax in axes.flat:
    ax.plot(...)
```

## `GridSpec`
```python
from matplotlib.gridspec import GridSpec
gs = GridSpec(3, 3)
ax1 = fig.add_subplot(gs[0, :])
```

## Layout engines
`fig.tight_layout()` or `constrained_layout=True` in `subplots`.

## Gotchas
**Shared axes** can hide tick labels — call `fig.align_labels()` for neatness.
""",
    32: r"""
## Goal
Text labels and **annotations** with arrows tying commentary to data features.

```python
ax.text(0.5, 0.9, 'title note', transform=ax.transAxes, ha='center')
ax.annotate('peak', xy=(x0, y0), xytext=(x0+1, y0+1),
            arrowprops=dict(arrowstyle='->', color='gray'))
```

## Transforms
- `transData` — data coords
- `transAxes` — 0..1 relative to axes box
- `transFigure` — relative to whole figure

## Gotchas
Annotations in **axes coords** survive zoom better for layout elements than data coords.
""",
    33: r"""
## Goal
Control tick **density**, **format**, major/minor ticks.

```python
from matplotlib.ticker import MaxNLocator, FuncFormatter
ax.xaxis.set_major_locator(MaxNLocator(6))
ax.xaxis.set_major_formatter(FuncFormatter(lambda x, pos: f'{x:.2f}'))
```

## Minor ticks
`ax.xaxis.set_minor_locator(MultipleLocator(0.5))`

## Hide ticks/labels
`ax.tick_params(axis='both', which='both', labelbottom=False)`

## Gotchas
Date ticks: use **matplotlib.dates** formatters when axis is datetime.
""",
    34: r"""
## Goal
Set defaults once (**rcParams**), swap **stylesheets**, keep figures consistent.

```python
plt.rcParams['figure.dpi'] = 120
plt.rcParams['font.size'] = 12
with plt.style.context('ggplot'):
    ...
```

## Stylesheets
`plt.style.available` — try `seaborn-v0_8`, `fivethirtyeight`, `dark_background`.

## Project hygiene
Check a small `mplstyle` or `rcParams` block into repo for reproducible plots.

## Gotchas
rcParams are **global** — `style.context` is safest for temporary experiments.
""",
    35: r"""
## Goal
3D lines, surfaces, contours — `mplot3d` toolkit.

```python
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401 — registers 3d
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(X, Y, Z, cmap='viridis', edgecolor='none')
```

## View

```python
ax.view_init(elev=20, azim=40)
```

## Gotchas
3D rendering is **not** as feature-rich as dedicated 3D tools; z-order can look odd for overlays.
""",
    36: r"""
## Goal
Statistical plotting on **tidy** DataFrames with less boilerplate.

```python
import seaborn as sns
sns.histplot(data=df, x='x', hue='g', kde=True)
sns.scatterplot(data=df, x='x', y='y', hue='g', size='s')
sns.jointplot(data=df, x='x', y='y', kind='kde')
sns.pairplot(df, hue='class')
sns.catplot(data=df, x='day', y='value', hue='city', kind='box')
```

## Facets
`row=` / `col=` in `relplot`/`displot`/`catplot` for small multiples.

## Gotchas
Seaborn evolves — prefer **`histplot`/`displot`** over older `distplot` patterns.
""",
    37: r"""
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
""",
    38: r"""
## Goal
Use sklearn's **Estimator** pattern consistently.

## Data layout
- `X` shape `(n_samples, n_features)` — float or int matrices.
- `y` shape `(n_samples,)` for single-output supervised.

## Core methods
| Method | Typical use |
|--------|-------------|
| `fit(X, y)` | Train supervised |
| `fit(X)` | Train unsupervised |
| `predict(X)` | Class/reg labels |
| `transform(X)` | Feature projection |
| `predict_proba` | Class probabilities |
| `score(X, y)` | default metric |

## Convenience
`fit_transform` = `fit` + `transform` when supported.

## Train/test
```python
from sklearn.model_selection import train_test_split
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, stratify=y, random_state=0)
```

## Gotchas
Most algorithms expect **numeric** arrays — encode categoricals first.
""",
    39: r"""
## Goal
Estimate **generalization**: holdout, **k-fold CV**, **grid search**, and read **learning/validation curves**.

## Why holdout
Fitting on all data then scoring same data → **optimistic** bias.

## Cross-validation
```python
from sklearn.model_selection import cross_val_score, GridSearchCV
cross_val_score(model, X, y, cv=5)
GridSearchCV(pipe, param_grid, cv=5, scoring='f1_macro')
```

## Bias–variance intuition
- **High bias** — too simple, underfits train & val.
- **High variance** — fits train, poor val (overfit).

## Learning curves
Plot score vs **training size** — tells if more data helps.

## Validation curves
Plot score vs **one hyperparameter** — see under/overfitting regions.

## Gotchas
**Data leakage** — any step using test stats (impute/scale on full dataset) invalidates estimates. Use **Pipeline**.
""",
    40: r"""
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
""",
    41: r"""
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
""",
    42: r"""
## Goal
Linear models for regression + classification; extend with **feature bases** and **regularization**.

## Plain regression
`LinearRegression` minimizes MSE (closed form / SGD variants internally).

## Nonlinear via bases
```python
from sklearn.preprocessing import PolynomialFeatures
poly = PolynomialFeatures(degree=3)
X2 = poly.fit_transform(X)
```

## Regularization
- **Ridge** `Ridge(alpha=...)` L2 — shrink coefficients.
- **Lasso** `Lasso(alpha=...)` L1 — sparsity (feature selection).
- **ElasticNet** mixes both.

## When to use
High-dimensional, correlated features → start with **Ridge**; need sparse model → **Lasso**.

## Gotchas
**Scale** features when using penalty — coefficients are not comparable across raw scales.
""",
    43: r"""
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
""",
    44: r"""
## Goal
**Trees** for interpretable splits; **random forests** for stable, strong defaults.

## Decision tree
`DecisionTreeClassifier(max_depth=...)`
- Pros: handles nonlinearity, mixed types (after encoding), easy rules.
- Cons: **high variance** — deep trees overfit.

## Random forest
Bagging many trees with **feature subsampling** at each split:
```python
RandomForestClassifier(n_estimators=200, max_features='sqrt', random_state=0)
```

## Regression
`RandomForestRegressor` for continuous targets.

## Diagnostics
`feature_importances_` — **impurity-based** importance (biased toward high-cardinality features).

## Gotchas
Extrapolation beyond training range is poor (piecewise constant predictions).
""",
    45: r"""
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
""",
    46: r"""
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
""",
    47: r"""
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
""",
    48: r"""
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
""",
    49: r"""
## Goal
Estimate smooth **density** `p_hat(x)` from samples via kernel smoothing.

```python
from sklearn.neighbors import KernelDensity
kde = KernelDensity(bandwidth=0.5, kernel='gaussian')
kde.fit(X)
logp = kde.score_samples(grid)
```

## Bandwidth
Too small → spiky; too large → oversmoothed. Tune with **cross-validated log-likelihood**.

## Curse of dimensionality
KDE works best in **low-D**; high-D needs huge data or different models.

## Generative classification (book)
Estimate `p(x|y)` per class via KDE → Bayes rule (competes with Naive Bayes assumptions differently).

## Gotchas
`score_samples` returns **log** density.
""",
    50: r"""
## Goal
End-to-end **object detection** pattern: features (HOG) + window + classifier — conceptual pipeline sklearn can prototype.

## HOG
Histogram of Oriented Gradients summarizes local edge directions (hand-engineered image feature).

## Sliding window
Scan patches at multiple positions/scales; classify **face vs not-face** (or object vs background).

## Hard negatives
Augment training with **false positives** from detector to reduce background mistakes.

## Evaluation
Precision/recall on localized boxes; **IoU** thresholds for "correct" detection.

## Modern context
Industrial detectors use **CNNs**, FPNs, anchors — this chapter teaches **pipeline thinking**, not SOTA.

## Gotchas
Class imbalance (mostly background) — balance sampling or weighted loss in real systems.
""",
}
