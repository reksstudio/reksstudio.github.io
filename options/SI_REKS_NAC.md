# `SI_REKS_NAC`

HTML: <https://reksstudio.github.io/manual/setup/#si_reks_nac>

Chapter: [9. Properties, Gradients, Couplings](https://reksstudio.github.io/manual/setup/index.md#response)

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

Root pairs `[I, J]` per cassette whose nonadiabatic couplings and conical-intersection topography are computed.

Type: array

Default: `[]`

```python
"si_reks_nac": [[[1, 2]]],
```

* Pairs `[I, J]` per SI cassette, in the spin order of [`SI_REKS_2SPIN`](https://reksstudio.github.io/options/SI_REKS_2SPIN.md) ([Cassette order](https://reksstudio.github.io/manual/setup/index.md#cassette-order)), `[[[I, J], ...], ...]`; `"ALL"` in place of the pair list of a cassette = every pair of its `SI_REKS_GRAD` roots. The call above couples S1 and S2 of cassette 0. Computed in `gradient()`; the roots of each pair join the gradient targets.
* Stores `SSR ROOT <I> -> ROOT <J> NONADIABATIC COUPLING` (1/a<sub>0</sub>, [Nonadiabatic coupling vectors](https://reksstudio.github.io/manual/properties/index.md#nac)) and `SSR ROOT <I> -> ROOT <J> CONICAL INTERSECTION TOPOGRAPHY` ([Conical-intersection topography](https://reksstudio.github.io/manual/properties/index.md#ci-topography)); cassette names: [Variable names](https://reksstudio.github.io/manual/properties/index.md#variable-names).
* Without `SI_REKS_GRAD` the followed root: [`SI_REKS_GRAD`](https://reksstudio.github.io/options/SI_REKS_GRAD.md).
