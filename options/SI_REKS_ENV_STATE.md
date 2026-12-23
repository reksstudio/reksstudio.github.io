# `SI_REKS_ENV_STATE`

HTML: <https://reksstudio.github.io/manual/setup/#si_reks_env_state>

Chapter: [9. Properties, Gradients, Couplings](https://reksstudio.github.io/manual/setup/index.md#response)

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

SI state whose density, in place of the SA density, polarizes the environment.

Type: array of arrays

Default: `[]` (SA density)

```python
"si_reks_env_state": [["S1"]],
```

* The SI state whose density polarizes the environment terms ([Environment terms](https://reksstudio.github.io/manual/setup/index.md#environment-terms)) in place of the SA density: one inner list per cassette as in `SI_REKS_PROPERTY_FOR`, one state in total, by root index or label.
* Orbitals and FONs of the SA ensemble are optimized in the potential of that state's density, and every SI state is an eigenstate in the same potential. The state is chosen by energy at the start and then followed by overlap.
* It is the followed state (`CURRENT ENERGY`) and, in `gradient()`, a gradient target.
* Not combined with `REKS_GEMINAL_DELOC` or `SI_REKS_DH`; gradients, couplings and relaxed properties need a response kernel of every term.
