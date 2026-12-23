# `SI_REKS_SOLVER`

HTML: <https://reksstudio.github.io/manual/setup/#si_reks_solver>

Chapter: [7. SA Pool and SI Cassettes](https://reksstudio.github.io/manual/setup/index.md#selecting)

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

Eigensolver of each SI cassette: LAPACK on every root, or Davidson on the lowest roots.

Type: `AUTO`|`DIRECT`|`DAVIDSON`

Default: `AUTO`

```python
"si_reks_solver": "DAVIDSON",
```

```log
==> SI Davidson solver (cassette 0) <==

    Roots                 7 (3 requested + 4 margin) of 115
    Convergence           1.000e-12

    Iter      Mean |R|       Max |R|   Remain   Applications   Time [s]
    -------------------------------------------------------------------
       1     8.721e-16     1.177e-15        0              8       0.01
    -------------------------------------------------------------------
    7 roots converged in 1 iterations, 22 operator applications.
[...]
    Computed states       7 of 115 (lowest roots, Davidson)
```

* `DIRECT`: every root, LAPACK on the dense Hamiltonian of the cassette. `DAVIDSON`: the lowest roots, block Davidson on the sparse Hamiltonian; how many: [SI eigensolver](https://reksstudio.github.io/manual/concepts/index.md#si-solver). `AUTO`: per cassette, `DIRECT` up to 4000 configurations, `DAVIDSON` above; the catalogs shipped with Psi4 stay below.
* On a Davidson cassette `SSR TOTAL ENERGIES (IN CASSETTE e)` holds the computed roots, and a count `-1` in `SI_REKS_REPORT_STATES`, `SI_REKS_STORE_STATES`, `SI_REKS_GRAD` or `SI_REKS_PROPERTY_FOR` stands for the 50 lowest roots.
