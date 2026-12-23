# Run-control reference — REKS Studio Learn

HTML: <https://reksstudio.github.io/learn/reference/run-control/>

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

[Learn](https://reksstudio.github.io/learn/index.md) › Run-control reference

# Run-control reference

## Guesses and restarts {#guesses}

Restarts read a restart file, a serialized Psi4 wavefunction; [`GUESS_ACTIVE_WINDOW`](https://reksstudio.github.io/learn/reference/options/index.md#row-guess_active_window) places the read orbitals in the active space. Seeding a first calculation: [Procedure](https://reksstudio.github.io/learn/procedure/index.md#procedure).

### Restart mechanism {#restart}

```python
E, wfn = psi4.energy("bhhlyp", restart_file="name.wfn.npy", return_wfn=True)   # read a restart file
wfn.to_file("name.wfn")                                                          # writes name.wfn.npy
```

* `restart_file` names a serialized `Wavefunction` (`.wfn.npy`). For a `.npy` file the driver sets `GUESS READ` and prints, from `energy()`, `Found user provided orbital data. Setting orbital guess to READ`; from `gradient()` and `optimize()`, `gradient: seeding orbital guess from <file> (GUESS set to READ).` (`optimize:` for `optimize()`). `psi4.core.Wavefunction.from_file(...)` only loads the file into a Python object; the SCF guess does not use it.
* A `restart_file` that names no file stops the run before the SCF with `FileNotFoundError`: `energy()` with Psi4's `No such file or directory`, `gradient()`, `optimize()` and `hessian()` with the path looked for and the current directory. These three read only `.npy` files; an existing file of another type, or an item that is not a path, is a `ValidationError`. A relative path is taken from the current directory at the moment of the call (an absolute path for drivers that change directory, [Optimization and dynamics](https://reksstudio.github.io/learn/branch/dynamics/index.md#opt-dynamics)).
* `"df_scf_guess"` acts only with `scf_type DIRECT`, where it runs a density-fitted SCF before the exact-integral SCF.
* Restart points: the previous geometry of a scan, a lower-level pre-optimization, a run that hit `maxiter` ([SCF hits MAXITER or continues unconverged](https://reksstudio.github.io/learn/diagnose/index.md#diag-maxiter)), or an RKS run at the same geometry ([Seed orbitals](https://reksstudio.github.io/learn/procedure/index.md#seed-orbitals)).
* A file written by REKS stores the core, then the active orbitals in slot order a, b, …, then the virtuals: the 0-based columns that integer tokens of [`GUESS_ACTIVE_WINDOW`](#guess_active_window) count. The `kA` labels of `Post-Iterations` number the orbitals by ε and are not columns. A file of another active space restores the orbitals only: `REKS READ: active space mismatch …; FON not restored, falling back to default`.
* Geometry of the file and of the run: a translation or rotation of the molecule carries the orbitals along (`GUESS READ: saved orbitals carried along the rigid motion of the molecule`); after a change of the internal coordinates a REKS file keeps its MO coefficients, orthonormalized in the new overlap.
* Read orbitals are evaluated as they are at iteration 1; converged ones are accepted there.

A scan ([Scans](https://reksstudio.github.io/learn/procedure/index.md#first-scans)) in code: [Scan with restarts: linear H₄](https://reksstudio.github.io/learn/branch/solvers/index.md#case-scan-h4); `psi4.core.clean()` removes the scratch files of the finished point.

`Pre-Iterations` reports the guess. A REKS restart file restores the orbitals and the FON sets of the run that wrote it; the `REKS orbitals` line is printed at every level:

```log
==> Pre-Iterations <==

SCF Guess: REKS orbitals restored from previous computation.

    FON sets restored from the saved wavefunction:
    n0: n0_a = 1.970714, n0_b = 1.390406;
    m0: m0_a = 1.970145, m0_b = 1.389772.
[...]
  REKS orbitals: core 6 / active 4 (4 electrons) / virtual 28
```

`MOLDEN_WRITE` (standard Psi4) writes the final orbitals to a Molden file for inspection of the active window ([Files](https://reksstudio.github.io/learn/reference/output/index.md#files)).

#### [`GUESS_ACTIVE_WINDOW`](https://reksstudio.github.io/learn/reference/options/index.md#row-guess_active_window) {#guess_active_window}

MOs of the read guess placed in the active columns, one token per active orbital: 0-based index, `HOMO-k` or `LUMO+k`.

Type: array

Default: `[]` (off)

```python
"guess_active_window": ["HOMO-1", "HOMO", "LUMO", "LUMO+1"],
```

* Moves the listed MOs of the read guess into the active MO columns by column swaps, one token per active orbital, in active-column order; a displaced MO takes the vacated column. Token order sets the pairs ([Pairing scheme](https://reksstudio.github.io/learn/concepts/index.md#pairing-scheme), [Choose the pairs](https://reksstudio.github.io/learn/procedure/index.md#choose-pairs)). The call above is for [`reks [4, 4]`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks).
* Tokens: 0-based MO indices or `HOMO`, `LUMO`, `HOMO-k`, `LUMO+k` of the loaded α occupation. The `GUESS READ: active window` line reports the resolved columns and swaps ([SCF converges instantly to a wrong energy after a restart](https://reksstudio.github.io/learn/diagnose/index.md#diag-wrong-window)).
* Requires `guess read` (a REKS run stops with a `ValidationError` otherwise); a non-REKS reference ignores the option. C1 only.
* If projection onto the current basis drops a read MO as linearly dependent, `REKS READ: WARNING` names it; the later columns shift, and the window may no longer match.

## Fractional occupation numbers (FONs) {#fons}

Each pair carries FONs with $n_p + n_q = 2$ ([Geminals](https://reksstudio.github.io/learn/concepts/index.md#geminals)); the free FON $n_p$ (first orbital of the pair) lies in a box (FONs restored from a REKS restart file are clamped to $[\eta, 2 - \eta]$):

$$
n_p \in [\,\ell,\; 2 - \eta\,], \qquad \ell = \begin{cases} \texttt{REKS\_<L>\_FON} & \text{if} \ge 0 \\ \eta & \text{otherwise} \end{cases}, \qquad \eta = \texttt{REKS\_FON\_MIN}.
$$

A FON pushed past an end of the box stops on it, and the SCF counts it converged there. A pair keeps its orbitals in their slots, also when its FON crosses 1: the printed $n_a$ can be below 1, $n_a < n_b$. The FONs are optimized at every SCF iteration, with every orbital solver, by a projected-Newton micro-solver with Armijo backtracking: one joint Newton solve over the FONs of each family ([FON set and generation](https://reksstudio.github.io/learn/concepts/index.md#fon-generation)). Each generation has its own lower-bound option ([`REKS_<L>_FON`](#reks_l_fon)).

### FON options {#fon-options}

#### [`REKS_FON_INTERP_DELTA`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_fon_interp_delta) {#reks_fon_interp_delta}

Parameter δ of the factor f(n_p n_q) that multiplies the coupling term of each geminal in the REKS energy.

Type: double

Default: `0.4`

```python
"reks_fon_interp_delta": 0.4,
```

* Parameter δ ≥ 0 of the factor f(x), x = n<sub>p</sub> n<sub>q</sub>, that multiplies the coupling Δ of each geminal in the energy ([Coupling Δ and factor f](https://reksstudio.github.io/learn/concepts/index.md#coupling)).

#### [`REKS_<L>_FON`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_l_fon) {#reks_l_fon}

Lower bound on the free FON n_p of every geminal of one FON generation ([`reks_n_fon`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_l_fon), [`reks_m_fon`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_l_fon), …); negative disables it.

Type: double

Default: `-1.0` each

```python
"reks_m_fon": 1.0,
```

Run: linear H₄ (1.6 Å), REKS(4,4), BH\&HLYP/6-31G, [`reks_m_fon`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_l_fon) 1.0.

```log
[REKS] REKS_M_FON lower bound = 1.00000000 (experimental limiter active)
```

Run: linear H₄ (1.6 Å), REKS(4,4), BH\&HLYP/6-31G, [`reks_m_fon`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_l_fon) 2.5.

```log
[REKS] WARNING: REKS_M_FON=2.50000000 exceeds maximum valid floor 1.99999999; clamped (FON frozen at upper boundary).
```

* One option per FON generation ([FON sets](https://reksstudio.github.io/learn/reference/index.md#fon-sets)). A non-negative value ℓ is the lower end of the box of the free FON n<sub>p</sub> of every geminal of that generation ([Fractional occupation numbers (FONs)](#fons)): n<sub>p</sub> stays variable in \[ℓ, 2 − m], m = [`REKS_FON_MIN`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_fon_min).
* The call above restricts n<sub>p</sub> of every generation-1 geminal to \[1, 2 − m]: it excludes n<sub>p</sub> \< n<sub>q</sub>, and n<sub>p</sub> may still reach the closed-shell limit 2 ([FONs of a geminal invert](https://reksstudio.github.io/learn/diagnose/index.md#diag-fon-inverted)). At [`REKS_REPORT_LEVEL`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_report_level) ≥ 4 an active floor prints the first line above.
* A value above 2 − m is clamped to 2 − m and the FON is frozen there, with the warning above ([`REKS_M_FON`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_l_fon) 2.5). Negative (the default) disables the bound; the lower end is then m.
* [`REKS_M_FON`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_l_fon) at the ceiling 2 − m with [`REKS_USE_TRAH`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_use_trah), in a molecule without core orbitals (hydrogen chains): the bonding orbitals of the pairs, and the antibonding ones, diagonalize among themselves the Fock matrix of the uniformly occupied active space, and E<sub>SA</sub> is stationary in all other rotations; the active orbitals stay delocalized along the chain.

FON micro-solver traces are printed at [`REKS_REPORT_LEVEL`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_report_level) ≥ 4.

#### FON micro-solver {#fon-micro}

| Option | Default | Meaning |
| - | - | - |
| [`REKS_FON_MICRO_NR_MAXITER`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_fon_micro_nr_maxiter) | `20` | Newton iteration cap per geminal block per SCF iteration. |
| [`REKS_FON_MICRO_LS_MAXITER`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_fon_micro_ls_maxiter) | `20` | Armijo backtracking (step halving) cap inside one Newton step. |
| [`REKS_FON_MICRO_CONVERGENCE`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_fon_micro_convergence) | `1e-12` | Step-norm convergence threshold. |
| [`REKS_FON_MICRO_MIN_EIGENVALUE`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_fon_micro_min_eigenvalue) | `1e-8` | Floor on the absolute eigenvalues of the reduced Hessian; negative curvature is flipped. |
| [`REKS_FON_MICRO_BOUNDARY_SKIN`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_fon_micro_boundary_skin) | `0.05` | A generation-0 multi-start seed landing within this distance of 0 or 2 counts as boundary-trapped and loses to an interior minimum. |
| [`REKS_FON_MIN`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_fon_min) | `1e-8` | Smallest distance m of any FON from 0 and 2, in (0, 1): SCF, FONs read from a file, SI-only FONs ([SI-only FONs](https://reksstudio.github.io/learn/concepts/index.md#si-only-fons)), CP-REKS. |

## SCF convergence engines {#scf-engines}

Three engines optimize the orbitals; most runs set at most `LEVEL_SHIFT` and [`REKS_USE_TRAH`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_use_trah).

### The three engines {#engines}

| [`REKS_USE_TRAH`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_use_trah) | [`REKS_GVB_DIIS`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_gvb_diis) | Iterations (trace tag) |
| - | - | - |
| false (default) | true (default) | the first [`REKS_GVB_DIIS_START`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_gvb_diis_start) − 1 iterations are level-shifted Fock steps without an accelerator (`SHIFT`), then GVB-DIIS (`ORB-GVB-DIIS`; `CFM-GVB-DIIS/SHIFT` with [`REKS_DIIS_FORMULATION`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_formulation) `CFM`) |
| true | not read | second-order solver for the entire SCF (`TRAH`, [`REKS_USE_TRAH`](#reks_use_trah)) |
| false | false | level-shifted Fock steps (`PLAIN/SHIFT`) |

`Iterations` prints a one-line legend, then one line per SCF iteration: `@REKS iter` (`@DF-REKS iter` with density fitting), E<sub>SA</sub>, its change, `|g|_F/nmo` and the engine tag. `|g|_F/nmo` is compared with `D_CONVERGENCE`; with $g_{pq} = -2\,(F_{pq} - F_{qp})$ the SA-REKS orbital gradient over the core–active, core–virtual, active–virtual and active–active rotations and $n$ the number of MOs it is

$$
|g|_F/\mathrm{nmo} = \lVert \mathbf g \rVert_F / n
$$

for every engine; with TRAH $\mathbf g$ is the gradient at relaxed FONs of the last accepted point. TRAH converges when $|\Delta E| <$ `E_CONVERGENCE` at a point with $\lVert \mathbf g \rVert_F \le n \cdot$ `D_CONVERGENCE`. GVB-DIIS converges when $|\Delta E| <$ `E_CONVERGENCE` and $|g|_F/\mathrm{nmo} <$ `D_CONVERGENCE` hold in [`REKS_GVB_GATE_STREAK`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_gvb_gate_streak) (default 2) consecutive iterations; the sign of $\Delta E$ is not tested, so the last iterations may rise within these bounds. A converged SCF ends with the line below (otherwise [SCF hits MAXITER or continues unconverged](https://reksstudio.github.io/learn/diagnose/index.md#diag-maxiter)):

```log
==> Iterations <==

|g|_F/nmo = ||g_orb||_F / nmo, SA-REKS orbital gradient.

                         Total Energy        Delta E       |g|_F/nmo

 @DF-REKS iter SAD:    -1.87313880488998   -1.87314e+00   0.00000e+00
 @DF-REKS iter   1:    -1.67191477831398    2.01224e-01   1.19453e-02 SHIFT
 @DF-REKS iter   2:    -1.85615375141309   -1.84239e-01   1.00535e-02 SHIFT
 @DF-REKS iter   3:    -1.85801940076403   -1.86565e-03   6.51017e-03 ORB-GVB-DIIS
[...]
 @DF-REKS iter  11:    -1.85941446727762   -6.66134e-16   8.71265e-11 ORB-GVB-DIIS

Energy and wave function converged.
```

#### [`REKS_USE_TRAH`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_use_trah) {#reks_use_trah}

Second-order orbital solver: trust-region Newton (TRAH) over all orbital rotations with relaxed FONs, in place of GVB-DIIS.

Type: bool

Default: `false`

```python
"reks_use_trah": True,
```

* Second-order solver (trace tag `TRAH`) in place of GVB-DIIS, whatever [`REKS_GVB_DIIS`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_gvb_diis) says: a trust-region Newton step over all orbital rotations with the analytic orbital Hessian, the FONs relaxed at every point ([Conn et al., Trust-Region Methods 2000](https://reksstudio.github.io/learn/concepts/index.md#conn2000-trust-region); TRAH for HF, Kohn–Sham and CASSCF: [Helmich-Paris, J. Chem. Phys. 2021, 154, 164104](https://reksstudio.github.io/learn/concepts/index.md#helmich-paris2021-trah-scf), [Helmich-Paris, J. Chem. Phys. 2022, 156, 204104](https://reksstudio.github.io/learn/concepts/index.md#helmich-paris2022-trah-casscf)).
* The eigenpairs (w<sub>i</sub>, x<sub>i</sub>) are those of H̃ in a space grown from g̃ by preconditioned residuals of the step equations; h is the trust radius. σ<sub>i</sub> = −1 for a mode of negative curvature, +1 otherwise, so that at μ = 0 the step is the Newton step; a negative mode that the previous step followed downhill can keep σ<sub>i</sub> = +1.
* A point with q ≥ 1 is rejected and the step repeated within h = |s|/4; ΔE is the energy change or, when it fails the test, ½ (g̃<sub>old</sub> + g̃<sub>new</sub>) · s. At an accepted point q > ¾ sets h = |s|/4, and q \< ¼ doubles h when h limited the step.
* The SCF converges to the stationary point next to the starting orbitals: the guess has to hold the bonding and the antibonding orbital of every pair ([Seed orbitals](https://reksstudio.github.io/learn/procedure/index.md#seed-orbitals)). Stop test: [The three engines](#engines).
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

#### [`REKS_GVB_DIIS`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_gvb_diis) {#reks_gvb_diis}

GVB-DIIS accelerator of the orbital optimization, in the formulation set by [`reks_diis_formulation`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_formulation).

Type: bool

Default: `true`

```python
"reks_gvb_diis": False,
```

* The GVB-DIIS accelerator, the default engine; its formulation is [`REKS_DIIS_FORMULATION`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_formulation). Not read with [`REKS_USE_TRAH`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_use_trah) true.

#### [`REKS_DIIS_FORMULATION`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_formulation) {#reks_diis_formulation}

GVB-DIIS formulation: extrapolation of the orbital-rotation generators κ, or of the composite multishell Fock matrix (`CFM`).

Type: `CFM`|`ORBITAL`

Default: `ORBITAL`

```python
"reks_diis_formulation": "CFM",
```

* `ORBITAL` (default; trace tag `ORB-GVB-DIIS`) extrapolates skew-symmetric rotation generators κ directly in the MO basis and bypasses Fock diagonalization each step ([Ionova and Carter, J. Chem. Phys. 1995, 102, 1251](https://reksstudio.github.io/learn/concepts/index.md#ionova1995-orbital-diis); the r-GDIIS variant of [Sethio et al., J. Phys. Chem. A 2024, 128, 2472](https://reksstudio.github.io/learn/concepts/index.md#sethio2024-r-gdiis)).
* `CFM` (trace tag `CFM-GVB-DIIS/SHIFT`) extrapolates the composite multishell Fock matrix, the multishell-Fock DIIS of [Muller et al., J. Chem. Phys. 1994, 100, 1226](https://reksstudio.github.io/learn/concepts/index.md#muller1994-gvb-diis), where every active orbital is its own shell (core = 1 shell, virtual = 1 shell).

#### [`REKS_GVB_DIIS_START`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_gvb_diis_start) {#reks_gvb_diis_start}

First SCF iteration of GVB-DIIS; earlier iterations run the level-shifted burn-in.

Type: int

Default: `3`

```python
"reks_gvb_diis_start": 5,
```

* SCF iteration at which GVB-DIIS takes over from the burn-in ([The three engines](#engines)).

#### [`REKS_GVB_LEVEL_SHIFT`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_gvb_level_shift) {#reks_gvb_level_shift}

Shell gap of the multishell Fock matrix in the `CFM` formulation of GVB-DIIS.

Type: double

Default: `1.0` (CFM only)

```python
"reks_gvb_level_shift": 1.0,
```

* Artificial shell gap of the CFM multishell Fock matrix, separate from `LEVEL_SHIFT`; unused with [`REKS_DIIS_FORMULATION`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_formulation) `ORBITAL` (the default).

### Level shift {#level-shift}

REKS reads Psi4's `LEVEL_SHIFT` / `LEVEL_SHIFT_CUTOFF`; when unset, REKS sets `LEVEL_SHIFT = 0.6` and `LEVEL_SHIFT_CUTOFF = 0.0` (the shift stays on for the whole SCF). The shift acts on the Fock-diagonalization steps (trace tags ending in `SHIFT`); `ORB-GVB-DIIS` and `TRAH` steps diagonalize no Fock matrix and carry no shift. It is a staircase over the active slots $k = 0, 1, \dots$ (ordered within each geminal by the diagonal Fock elements) and the virtuals, with base shift $s$:

$$
\Delta\varepsilon_k = (k+1)\,s, \qquad \Delta\varepsilon_{\mathrm{virt}} = (n_{\mathrm{act}}+1)\,s.
$$

#### [`LEVEL_SHIFT_ADAPT`](https://reksstudio.github.io/learn/reference/options/index.md#row-level_shift_adapt) {#level_shift_adapt}

Adaptive base of the staircase level shift: decays while the orbitals are stable, grows back up to `level_shift` on swaps or strong mixing.

Type: bool

Default: `true`

```python
"level_shift_adapt": False,
```

* True: the base shift equals `LEVEL_SHIFT` through iteration 3; afterwards it decays (factor 0.5–0.95) when the previous iteration had no orbital swaps and maximal active mixing below 0.15, and grows by a factor 1.5 when the previous iteration had swaps or mixing above 0.30; it stays within \[0.01, `LEVEL_SHIFT`].
* False holds the base shift at `LEVEL_SHIFT` for every iteration.

### Expert stabilizers {#expert-stabilizers}

The two expert groups of [Option table](https://reksstudio.github.io/learn/reference/options/index.md#option-table) (angle filtering, SVD conditioning, Tikhonov ridging; the no-progress and step-cap monitor, the basin-transition detector) act automatically on GVB-DIIS steps. The monitor restarts GVB-DIIS at the current orbitals. [`REKS_REPORT_LEVEL`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_report_level) 4 shows what fires. A GVB-DIIS run that ends unconverged at `MAXITER` returns to its iterate of lowest orbital gradient.

GVB-DIIS keeps the last `DIIS_MAX_VECS` (default 10) error vectors; a new vector replaces the oldest. The angle filter ([`REKS_DIIS_COND_ANGLE_FILTER`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_cond_angle_filter)) keeps the newest vector $\mathbf e_0$ and tests the others from newer to older on their differences $\mathbf d_i = \mathbf e_i - \mathbf e_0$; vector $i$ is dropped when

$$
\delta\,\lVert \mathbf e_i \rVert^2 \ge \lVert \mathbf e_0 \rVert^2, \qquad c_{\max} \lVert \mathbf d_i \rVert^2 \le \lVert \mathbf e_0 \rVert^2, \qquad \text{or} \qquad \sin\varphi_i = \frac{\lVert (\mathbf 1 - \mathbf P)\,\mathbf d_i \rVert}{\lVert \mathbf d_i \rVert} < c_s,
$$

with $\mathbf P$ the projector on the differences kept so far, $\delta$ = [`REKS_DIIS_COND_STALE_DELTA`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_cond_stale_delta), $c_{\max}$ = [`REKS_DIIS_COND_COEFF_NORM_MAX`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_cond_coeff_norm_max), $c_s$ = [`REKS_DIIS_COND_ANGLE_CUTOFF`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_cond_angle_cutoff).

#### GVB-DIIS conditioning chain (expert) {#diis-conditioning}

| Option | Default | Meaning |
| - | - | - |
| [`REKS_DIIS_COND_ANGLE_FILTER`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_cond_angle_filter) | `true` | Enables the angle filter with stale-drop that prunes near-dependent and stale GVB-DIIS error vectors. |
| [`REKS_DIIS_COND_ANGLE_CUTOFF`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_cond_angle_cutoff) | `0.1` | Angle-filter cutoff c_s: smallest sine of the angle to the kept differences for a GVB-DIIS error vector to stay. |
| [`REKS_DIIS_COND_STALE_DELTA`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_cond_stale_delta) | `1e-4` | Stale-drop threshold δ: GVB-DIIS error vectors with norm above the newest norm / √δ are dropped; 0 switches it off. |
| [`REKS_DIIS_COND_KAPPA_BYPASS`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_cond_kappa_bypass) | `1e9` | Condition number of the GVB-DIIS error matrix above which the SVD-conditioned solve replaces the plain bordered solve. |
| [`REKS_DIIS_COND_SVD_RCOND`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_cond_svd_rcond) | `1e-8` | Relative singular-value cutoff of the SVD-conditioned GVB-DIIS solve. |
| [`REKS_DIIS_COND_COEFF_NORM_MAX`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_cond_coeff_norm_max) | `1e3` | Bound c_max on the GVB-DIIS coefficient norm \|c\|², also used by the angle filter to drop near-duplicate error vectors. |
| [`REKS_DIIS_COND_TIKHONOV`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_cond_tikhonov) | `true` | Enables the Tikhonov ridge on the SVD-conditioned GVB-DIIS solve. |
| [`REKS_DIIS_COND_TIKHONOV_SCALE`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_cond_tikhonov_scale) | `0.0` | Ridge magnitude of the Tikhonov-regularized GVB-DIIS SVD solve; 0 applies no ridge. |

#### GVB-DIIS monitors (expert) {#diis-monitors}

| Option | Default | Meaning |
| - | - | - |
| [`REKS_DIIS_MON_NONMONOTONE_M`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_mon_nonmonotone_m) | `3` | Depth M of the energy reference of the GVB-DIIS no-progress monitor: min E_SA over the last M iterations; 1 = monotone. |
| [`REKS_GVB_GATE_STREAK`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_gvb_gate_streak) | `2` | Consecutive iterations meeting the energy and gradient thresholds before GVB-DIIS reports convergence. |
| [`REKS_DIIS_GUARD_LATCH_GRACE`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_guard_latch_grace) | `3` | Consecutive iterations without a basin transition after which the GVB-DIIS basin-transition detector clears its latch. |
| [`REKS_DIIS_MON_PROGRESS_EPS`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_mon_progress_eps) | `1e-2` | Sufficient-decrease fraction ε: a GVB-DIIS iterate counts as progress only if ‖g_orb‖ ≤ (1 − ε) × best ‖g_orb‖. |
| [`REKS_DIIS_FON_BRANCH_CUTOFF`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_fon_branch_cutoff) | `0.1` | Largest FON change from the best iterate at or above which an energy drop below it counts as a GVB-DIIS basin transition. |
| [`REKS_DIIS_RESTART_BUDGET`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_restart_budget) | `2` | GVB-DIIS monitor restarts without sufficient improvement after which the monitor is silent until the best iterate improves. |
| [`REKS_DIIS_MON_CYCLE`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_mon_cycle) | `true` | Enables the GVB-DIIS no-progress / step-cap monitor, which restarts the base map at the current orbitals. |
| [`REKS_DIIS_MON_CYCLE_WINDOW`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_mon_cycle_window) | `12` | Iterations without an E_SA descent or a sufficient ‖g_orb‖ decrease before the GVB-DIIS cycle monitor restarts. |
| [`REKS_DIIS_MON_CYCLE_CAP_STREAK`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_mon_cycle_cap_streak) | `3` | Consecutive `ORBITAL` step-cap hits before the GVB-DIIS cycle monitor restarts. |
| [`REKS_DIIS_ORB_BASE_MAP_DAMP`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_diis_orb_base_map_damp) | `0.6` | Damping α of the `ORBITAL` GVB-DIIS Newton step from the re-anchored frame after a restart. |

## Geminal delocalization {#geminal-deloc}

[`REKS_GEMINAL_DELOC`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_geminal_deloc) rotates each generation-0 pair whose Löwdin IPR lies in the upper half of its range under rotations of the pair to the IPR minimum (the most delocalized frame of the pair), converges the SCF again from the rotated orbitals, and keeps the rotated solution only if its E<sub>SA</sub> is lower.

### Delocalization options {#geminal-deloc-options}

#### [`REKS_GEMINAL_DELOC`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_geminal_deloc) {#reks_geminal_deloc}

After the SCF, rotates generation-0 pairs past the IPR midpoint to their IPR minimum and reconverges; kept if lower in E_SA.

Type: bool

Default: `false`

```python
"reks_geminal_deloc": True,
```

Run: 90° C₂H₄, REKS(2,2), BH\&HLYP/6-31G, from a localized seed.

```log
==> REKS Geminal Delocalization <==

  Geminal  MO a  MO b          x  angle (deg)
        0     8     9   1.000000     -45.0000

  x: position of the pair's Loewdin frame between the minimum (0) and the maximum (1) of
     IPR_ab = sum_A [p_a(A)^2 + p_b(A)^2] over rotations of the pair; rotated to the minimum
     when x > 1/2. The SCF restarts from the rotated orbitals.
```

Run: 90° C₂H₄, REKS(2,2), BH\&HLYP/6-31G, from a localized seed.

```log
==> REKS Geminal Delocalization <==

  E_SA before rotation       -78.351265591745
  E_SA after rotation        -78.362111811377
  Rotated solution kept (lower E_SA).
```

Run: 90° C₂H₄, REKS(2,2), HF/6-31G(d), TRAH, from the localized BH\&HLYP orbitals.

```log
==> REKS Geminal Delocalization <==

  E_SA before rotation       -77.884884825216
  E_SA after rotation        -77.879948708032
  Rotated solution rejected; SCF restarts from the orbitals before the rotation.
```

* After the SCF converges, the orbital pair (a, b) of every generation-0 geminal is tested: IPR<sub>ab</sub>, the Löwdin inverse participation ratio of the pair, runs over \[IPR<sub>ab</sub>(0) + α − r, IPR<sub>ab</sub>(0) + α + r] under the rotation θ, and x is the position of the current orbitals in that range (0 = minimum, 1 = maximum). A pair with x > 1/2 is rotated by θ<sup>\*</sup> to the minimum; a pair with r ≤ 64 ε IPR<sub>ab</sub>(0) (ε the machine epsilon) is left alone. Sweeps over all pairs repeat until one rotates nothing; the FONs are not changed.
* First block: the rotated pairs (geminal, 1-based MO numbers, x, θ<sup>\*</sup> in degrees); the SCF then converges again from the rotated orbitals. Without a pair at x > 1/2 the block reads `No geminal orbital pair with x > 1/2.` and no further SCF runs.
* Second block: the rotated solution is kept when its SCF converges with E<sub>SA</sub>(after) \< E<sub>SA</sub>(before) − `E_CONVERGENCE`; otherwise the SCF converges once more from the orbitals before the rotation. The SI step, properties and gradients follow the final solution.
* C<sub>2</sub>H<sub>4</sub> at 90°, BH\&HLYP/6-31G, SSR(2,2) with the all-α determinant, from a localized seed (the active pair of the delocalized solution rotated by 45°, n = 2): without the option the SCF stays there, E<sub>SA</sub> = −78.351265591745 E<sub>h</sub>, n = 0/2; with it x = 1, θ<sup>\*</sup> = −45°, and the SCF reaches E<sub>SA</sub> = −78.362111811377 E<sub>h</sub>, n<sub>a</sub> = 1, the solution of the 0° → 90° restart chain (first two blocks above).
* HF/6-31G(d) with [`REKS_USE_TRAH`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_use_trah), seeded by the converged localized BH\&HLYP orbitals: the localized solution, E<sub>SA</sub> = −77.884884825216 E<sub>h</sub>, lies below the delocalized one, −77.879948708032 E<sub>h</sub>, which the SCF from the rotated orbitals reaches (θ<sup>\*</sup> = −45°); the rotation is rejected (third block).

$$
a' = a\cos\theta + b\sin\theta, \qquad b' = -a\sin\theta + b\cos\theta
$$

$$
p_A(i) = \sum_{\mu \in A} \tilde C_{\mu i}^{\,2}, \qquad t_A(a,b) = \sum_{\mu \in A} \tilde C_{\mu a} \tilde C_{\mu b}, \qquad \tilde{\mathbf C} = \mathbf S^{1/2}\mathbf C
$$

$$
\mathrm{IPR}_{ab}(\theta) = \sum_A \big[p_A(a')^2 + p_A(b')^2\big] = \mathrm{IPR}_{ab}(0) + \alpha\,(1 - \cos 4\theta) + \beta \sin 4\theta
$$

$$
\alpha = \sum_A \Big[t_A(a,b)^2 - \tfrac14\big(p_A(a) - p_A(b)\big)^2\Big], \qquad \beta = \sum_A t_A(a,b)\big(p_A(a) - p_A(b)\big)
$$

$$
r = \sqrt{\alpha^2 + \beta^2}, \qquad \mathrm{IPR}_{ab}(\theta) \in \big[\mathrm{IPR}_{ab}(0) + \alpha - r,\ \mathrm{IPR}_{ab}(0) + \alpha + r\big]
$$

$$
x = \frac{r - \alpha}{2r}, \qquad \theta^{*} = -\tfrac14\,\mathrm{atan2}(\beta, \alpha), \qquad \mathrm{IPR}_{ab}(\theta^{*}) = \mathrm{IPR}_{ab}(0) - 2 r x
$$
