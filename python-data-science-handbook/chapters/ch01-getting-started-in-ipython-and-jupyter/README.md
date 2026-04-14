# Chapter 1. Getting Started in IPython and Jupyter

**Part I.** Jupyter: Beyond Normal Python

**Book:** Jake VanderPlas - *Python Data Science Handbook* (O'Reilly).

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

---

*Educational notes derived from the book's topics. Not an excerpt; cite the book for attribution.*
