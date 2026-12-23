# `SI_REKS_DH_ROOTS`

HTML: <https://reksstudio.github.io/manual/setup/#si_reks_dh_roots>

Chapter: [7. SA Pool and SI Cassettes](https://reksstudio.github.io/manual/setup/index.md#selecting)

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

Number k of lowest SI roots that a `SPECTRAL` cassette corrects.

Type: array of int

Default: —

```python
"si_reks_dh_roots": [5],
```

* One integer per cassette, required with a `SPECTRAL` cassette: k ≥ 1, or `-1` = every physical root (on a Davidson cassette the 50 lowest); `0` for a `SCALAR` cassette. k grows over every next root within `REKS_GRAD_DEGEN_TOL` of its neighbour.
* An explicit `SI_REKS_STORE_STATES` entry above k is an input error.
