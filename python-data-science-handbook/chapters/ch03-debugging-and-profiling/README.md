# Chapter 3. Debugging and Profiling

**Part I.** Jupyter: Beyond Normal Python

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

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

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
