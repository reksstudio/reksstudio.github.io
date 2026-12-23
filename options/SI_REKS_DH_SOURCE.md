# `SI_REKS_DH_SOURCE`

HTML: <https://reksstudio.github.io/manual/setup/#si_reks_dh_source>

Chapter: [7. SA Pool and SI Cassettes](https://reksstudio.github.io/manual/setup/index.md#selecting)

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

Zero-order energy of the `si_reks_dh` correction, one name per cassette: E_PPS, or the SI roots of a window (`SPECTRAL`).

Type: array of str

Default: `SCALAR` for every cassette

```python
"si_reks_dh_source": ["SPECTRAL"],
```

* One name per cassette, in the order of [Cassette order](https://reksstudio.github.io/manual/setup/index.md#cassette-order); needs `SI_REKS_DH`. `SCALAR`: the zero-order energy is E<sub>PPS</sub> for every configuration, as in the formula of [`SI_REKS_DH`](https://reksstudio.github.io/options/SI_REKS_DH.md).
* `SPECTRAL`: the zero-order energies are the SI roots E<sub>m</sub> themselves. The k lowest roots ([`SI_REKS_DH_ROOTS`](https://reksstudio.github.io/options/SI_REKS_DH_ROOTS.md)) are corrected by Δ, q the eigenstates and λ<sub>q</sub> the eigenvalues of H<sub>QQ</sub>; the states of the cassette are the k eigenstates of H<sub>eff</sub>.

$$
\mathbf H_{\mathrm{eff}} = \mathrm{diag}(E_m) + \boldsymbol\Delta, \qquad \Delta_{mn} = \tfrac12\sum_q V_{mq}V_{qn}\Big(\frac{1}{E_m - \lambda_q} + \frac{1}{E_n - \lambda_q}\Big)
$$
