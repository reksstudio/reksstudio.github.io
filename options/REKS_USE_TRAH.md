# `REKS_USE_TRAH`

HTML: <https://reksstudio.github.io/manual/run-control/#reks_use_trah>

Chapter: [12. SCF Convergence Engines](https://reksstudio.github.io/manual/run-control/index.md#scf-engines)

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

Second-order orbital solver: trust-region Newton (TRAH) over all orbital rotations with relaxed FONs, in place of GVB-DIIS.

Type: bool

Default: `false`

```python
"reks_use_trah": True,
```

* Second-order solver (trace tag `TRAH`) in place of GVB-DIIS, whatever `REKS_GVB_DIIS` says: a trust-region Newton step over all orbital rotations with the analytic orbital Hessian, the FONs relaxed at every point ([Conn et al., Trust-Region Methods 2000](https://reksstudio.github.io/manual/reference/index.md#conn2000-trust-region); TRAH for HF, Kohn–Sham and CASSCF: [Helmich-Paris, J. Chem. Phys. 2021, 154, 164104](https://reksstudio.github.io/manual/reference/index.md#helmich-paris2021-trah-scf), [Helmich-Paris, J. Chem. Phys. 2022, 156, 204104](https://reksstudio.github.io/manual/reference/index.md#helmich-paris2022-trah-casscf)).
* The eigenpairs (w<sub>i</sub>, x<sub>i</sub>) are those of H̃ in a space grown from g̃ by preconditioned residuals of the step equations; h is the trust radius. σ<sub>i</sub> = −1 for a mode of negative curvature, +1 otherwise, so that at μ = 0 the step is the Newton step; a negative mode that the previous step followed downhill can keep σ<sub>i</sub> = +1.
* A point with q ≥ 1 is rejected and the step repeated within h = |s|/4; ΔE is the energy change or, when it fails the test, ½ (g̃<sub>old</sub> + g̃<sub>new</sub>) · s. At an accepted point q > ¾ sets h = |s|/4, and q \< ¼ doubles h when h limited the step.
* The SCF converges to the stationary point next to the starting orbitals: the guess has to hold the bonding and the antibonding orbital of every pair ([Seed orbitals](https://reksstudio.github.io/manual/first-calculation/index.md#seed-orbitals)). Stop test: [The three engines](https://reksstudio.github.io/manual/run-control/index.md#engines).
* After the SCF the output gives `TRAH: N points evaluated, n of them rejected, m products of the orbital Hessian.`, stored as `REKS TRAH POINTS`, `REKS TRAH REJECTED POINTS`, `REKS TRAH PRODUCTS`.

$$
\tilde E(\mathbf C) = \min_{\mathbf n} E_{\mathrm{SA}}(\mathbf C, \mathbf n), \qquad \mathbf C \to \mathbf C\,e^{\mathbf K(\mathbf s)}, \qquad \tilde{\mathbf g} = \nabla\tilde E, \quad \tilde{\mathbf H} = \nabla^2\tilde E
$$

$$
\tilde{\mathbf H}\,\mathbf x_i = w_i\,\mathbf x_i, \qquad \mathbf s = \sum_i y_i\,\mathbf x_i, \qquad y_i = -\sigma_i\,\frac{\mathbf x_i\cdot\tilde{\mathbf g}}{|w_i| + \mu}, \qquad \mu = \min\{\mu \ge 0 : |\mathbf s| \le h\}
$$

$$
q = \frac{|\Delta E - \sum_i m_i|}{\sum_i |m_i|}, \qquad m_i = y_i\,\mathbf x_i\cdot\tilde{\mathbf g} + \tfrac12 w_i y_i^2
$$
