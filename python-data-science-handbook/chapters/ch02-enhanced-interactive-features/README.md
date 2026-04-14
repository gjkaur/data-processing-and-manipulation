# Chapter 2. Enhanced Interactive Features

**Part I.** Jupyter: Beyond Normal Python

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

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

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
