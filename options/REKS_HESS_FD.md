# `REKS_HESS_FD`

HTML: <https://reksstudio.github.io/manual/setup/#reks_hess_fd>

Chapter: [9. Properties, Gradients, Couplings](https://reksstudio.github.io/manual/setup/index.md#response)

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

Permits `hessian()` and `frequency()` by finite differences.

Type: bool

Default: `false`

```python
"reks_hess_fd": True,
```

* REKS has no analytic Hessian: `hessian()` and `frequency()` stop unless this option is true or `dertype` is given. SA-REKS differentiates analytic gradients (energies when they are not available), SI-SA-REKS energies.
* `dertype=1` (SA-REKS only) or `dertype=0` runs the finite differences whatever this option.
