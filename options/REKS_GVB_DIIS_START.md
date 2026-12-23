# `REKS_GVB_DIIS_START`

HTML: <https://reksstudio.github.io/manual/run-control/#reks_gvb_diis_start>

Chapter: [12. SCF Convergence Engines](https://reksstudio.github.io/manual/run-control/index.md#scf-engines)

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

First SCF iteration of GVB-DIIS; earlier iterations run the level-shifted burn-in.

Type: int

Default: `3`

```python
"reks_gvb_diis_start": 5,
```

* SCF iteration at which GVB-DIIS takes over from the burn-in ([The three engines](https://reksstudio.github.io/manual/run-control/index.md#engines)).
