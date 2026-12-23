# `REKS_GRAD_FD_FALLBACK`

HTML: <https://reksstudio.github.io/manual/setup/#reks_grad_fd_fallback>

Chapter: [9. Properties, Gradients, Couplings](https://reksstudio.github.io/manual/setup/index.md#response)

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

Permits finite differences of energies in `gradient()` when the analytic gradient is not available.

Type: bool

Default: `false`

```python
"reks_grad_fd_fallback": True,
```

* Without an analytic gradient `gradient()` stops and lists the reasons: an `SCF_TYPE` other than `PK`, `DIRECT`, `OUT_OF_CORE`, `DF`, `MEM_DF`, `DISK_DF`; `RELATIVISTIC`; `PERTURB_WITH` `SPHERE` or `DX`; an environment term without nuclear derivative ([Environment terms](https://reksstudio.github.io/manual/setup/index.md#environment-terms)); for SI states also an empty `SI_REKS_CONFIGS` or a missing gradient catalog.
* True: `gradient()` prints the reasons and differentiates energies by finite differences, for the followed root only, without couplings. `gradient(..., dertype=0)` does the same whatever this option.
