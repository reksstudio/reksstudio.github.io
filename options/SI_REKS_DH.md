# `SI_REKS_DH`

HTML: <https://reksstudio.github.io/manual/setup/#si_reks_dh>

Chapter: [7. SA Pool and SI Cassettes](https://reksstudio.github.io/manual/setup/index.md#selecting)

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

Adds to the SI Hamiltonian the second-order effect of one-electron transfers between geminals.

Type: bool

Default: `false`

```python
"si_reks_dh": True,
```

* Inter-geminal dressing of every SI cassette, for HF and DFT. The determinants q, outside the configurations, have one electron moved from one geminal of pairing scheme 0 to another; H<sub>QQ</sub> is block-diagonal in q. E<sub>PPS</sub> is the energy of the scheme-0 PPS configuration, which the SA pool has to hold. The overlap and the number of configurations stay the same.
* Gradients, couplings and relaxed properties contain the response of the dressing; unrelaxed properties are those of the configurations. The SI-only FONs are relaxed without it. Not combined with `SI_REKS_ENV_STATE`.
* From `REKS_REPORT_LEVEL` 3, up to 8 active orbitals, `SSR CONFIGURATION DRESSING (IN CASSETTE e)` holds the correction and `SSR CONFIGURATION HAMILTONIAN (IN CASSETTE e)` the sum H′.

$$
\mathbf H' = \mathbf H + \mathbf W\,\mathbf G\,\mathbf W^{\mathsf T}, \qquad W_{iq} = \langle\Psi_i|\hat H|q\rangle, \qquad \mathbf G = \big(E_{\mathrm{PPS}}\mathbf 1 - \mathbf H_{QQ}\big)^{-1}
$$
