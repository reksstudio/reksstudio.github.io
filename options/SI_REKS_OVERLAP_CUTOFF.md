# `SI_REKS_OVERLAP_CUTOFF`

HTML: <https://reksstudio.github.io/manual/setup/#si_reks_overlap_cutoff>

Chapter: [7. SA Pool and SI Cassettes](https://reksstudio.github.io/manual/setup/index.md#selecting)

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

Overlap eigenvalues <code>s ≤ cutoff · s<sub>max</sub></code> of the SI basis are treated as null space and dropped.

Type: double

Default: `1e-10`

```python
"si_reks_overlap_cutoff": 1e-8,
```

* Eigenvectors of the SI overlap with s ≤ cutoff · s<sub>max</sub> form the null space and are removed before diagonalization ([SI Hamiltonian and overlap](https://reksstudio.github.io/manual/properties/index.md#si-matrices)).
* Ghost roots (configurations with s just above the cutoff): [Adiabatic (SSR) states](https://reksstudio.github.io/manual/concepts/index.md#ssr-states).
* The printed σ = cutoff · s<sub>max</sub>: `Regularization … sigma = σ: the N configurations span r dimensions (K overlap null modes removed)`. A larger cutoff removes more modes; the number of roots is capped by r.
* Large active spaces, spurious lowest root: signs and the value 1e-4 in [Ghost states and a collapsed SI spectrum](https://reksstudio.github.io/manual/diagnose/index.md#diag-ghost-states).
