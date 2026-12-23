# `REKS_DIIS_COND_COEFF_NORM_MAX`

HTML: <https://reksstudio.github.io/manual/reference/#gvb-diis-conditioning-chain-expert>

Chapter: [17. Option Table](https://reksstudio.github.io/manual/reference/index.md#option-table)

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

Default: `1e3`

Meaning: Bound c_max on the GVB-DIIS coefficient norm |c|², also used by the angle filter to drop near-duplicate error vectors.

Used in: §12
