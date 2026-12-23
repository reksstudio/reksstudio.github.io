# `REKS_GRAD_DEGEN_TOL`

HTML: <https://reksstudio.github.io/manual/setup/#reks_grad_degen_tol>

Chapter: [9. Properties, Gradients, Couplings](https://reksstudio.github.io/manual/setup/index.md#response)

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

Gap below which a requested root is flagged as quasi-degenerate.

Type: double

Default: `1e-6`

```python
"reks_grad_degen_tol": 1e-5,
```

* Gap (E<sub>h</sub>) below which a requested root is computed with a quasi-degeneracy warning.
* On a Davidson cassette the computed set also grows over every next root within this gap of its neighbour ([SI eigensolver](https://reksstudio.github.io/manual/concepts/index.md#si-solver)); the window of a `SPECTRAL` cassette grows the same way ([`SI_REKS_DH_ROOTS`](https://reksstudio.github.io/options/SI_REKS_DH_ROOTS.md)).
