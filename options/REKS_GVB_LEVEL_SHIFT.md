# `REKS_GVB_LEVEL_SHIFT`

HTML: <https://reksstudio.github.io/manual/run-control/#reks_gvb_level_shift>

Chapter: [12. SCF Convergence Engines](https://reksstudio.github.io/manual/run-control/index.md#scf-engines)

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

Shell gap of the multishell Fock matrix in the `CFM` formulation of GVB-DIIS.

Type: double

Default: `1.0` (CFM only)

```python
"reks_gvb_level_shift": 1.0,
```

* Artificial shell gap of the CFM multishell Fock matrix, separate from `LEVEL_SHIFT`; unused with `REKS_DIIS_FORMULATION` `ORBITAL` (the default).
