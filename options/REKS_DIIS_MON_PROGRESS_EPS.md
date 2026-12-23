# `REKS_DIIS_MON_PROGRESS_EPS`

HTML: <https://reksstudio.github.io/manual/reference/#gvb-diis-monitors-expert>

Chapter: [17. Option Table](https://reksstudio.github.io/manual/reference/index.md#option-table)

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

Default: `1e-2`

Meaning: Sufficient-decrease fraction ε: a GVB-DIIS iterate counts as progress only if ‖g_orb‖ ≤ (1 − ε) × best ‖g_orb‖.

Used in: 
