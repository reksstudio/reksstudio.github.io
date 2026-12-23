# `REKS_CPREKS_CONV`

HTML: <https://reksstudio.github.io/manual/setup/#reks_cpreks_conv>

Chapter: [9. Properties, Gradients, Couplings](https://reksstudio.github.io/manual/setup/index.md#response)

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

Residual threshold of the CP-REKS (Z-vector) solver. `reks_cpreks_maxiter` (200) bounds its rounds.

Type: double

Default: `1e-9`

```python
"reks_cpreks_conv": 1e-10,
```

```log
==> Coupled-perturbed REKS (CP-REKS, Z-vector) solver <==

    For                   relaxed properties of S1, S2 (cassette 0);
                          gradients of S1, S2 (cassette 0);
                          NAC S1/S2 (cassette 0)
    Equations             3: 2 states + 1 for NAC S1/S2 (cassette 0)
    Maxiter               200
    Convergence           1.000e-09
    Orbital rotations     310

    Iter      Mean |R|       Max |R|   Remain   Time [s]
    ----------------------------------------------------
       1     7.779e-02     1.070e-01        3       0.02
       2     3.164e-02     3.980e-02        3       0.04
[...]
      15     1.705e-09     1.705e-09        1       0.22
      16     1.057e-10     1.057e-10        0       0.24
    ----------------------------------------------------
    Z-vectors converged in 16 iterations.
```

```log
==> CP-REKS: SCF convergence error of the target energies <==

    State     Cassette    E error [eV]
    ----------------------------------
    S0               0       +2.34e-11
    S1               0       -1.62e-09
    ----------------------------------

    Pair      Cassette    Gap [eV]    Gap error [eV]
    ------------------------------------------------
    S0/S1            0       6.896         -1.64e-09
    ------------------------------------------------
    E error = E - E(stationary SA-REKS orbitals) = -Z.g to first order; Z: CP-REKS solution of the state,
    g: SA-REKS orbital gradient at the returned orbitals, |g|_F/nmo = 8.7e-11.
    Gap error of pair I/J = E error(J) - E error(I).
```

* CP-REKS (Z-vector) residual threshold, relative to max(1, ‖b‖). One solve serves the relaxed properties, gradients and NACs of the run.
* The solver block is printed when `SI_REKS_PROPERTY_FOR` names states, or in `gradient()` with `SI_REKS_GRAD` or `SI_REKS_NAC`, at `REKS_REPORT_LEVEL` ≥ 2 and Psi4 `PRINT` ≥ 1 (defaults).
* Converged: `Remain` reaches 0 and the block ends with `Z-vectors converged in N iterations.`. Non-convergence ends the run with `no convergence in N rounds`.
* A target t closes at max(threshold, 10 ε ‖A‖ ‖Z<sub>t</sub>‖), ε the machine epsilon, ‖A‖ = max(max<sub>i</sub> |A<sub>ii</sub>|, max ‖A d‖ over the unit search directions d): below that the residual is roundoff of the operator. Targets closed at this floor are counted after the converged line (`N target(s) closed at the roundoff floor 10 eps |A| |Z|`). When the explicit residual of a target exceeds this bound, every open target continues from its explicit residual in a new search space.
* Second block: the error of each target energy, and of the gap of each NAC pair, from the finite SCF convergence, to first order E − E(stationary SA-REKS orbitals) = −Z · g, g the SA-REKS orbital gradient at the returned orbitals. Too large an error: a smaller `D_CONVERGENCE`.
