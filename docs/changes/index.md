# Changes — REKS Studio

HTML: <https://reksstudio.github.io/docs/changes/>

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

[Documentation](https://reksstudio.github.io/docs/index.md)

# Changes

### Psi4 `d651cd634`, 2026-12-22

* Stored variables have new names: per root, per pair and per cassette, `SSR … (IN CASSETTE e)`, `SA-REKS …` ([Variable names](https://reksstudio.github.io/manual/properties/index.md#variable-names)).
* [`SI_REKS_ANALYSIS`](https://reksstudio.github.io/options/SI_REKS_ANALYSIS.md) unset computes the transition moments, natural orbitals, densities and fragment couplings; dipoles, charges, spins, bond indices, radical indices, NTOs and exciton descriptors are requested by name. [`SI_REKS_REPORT_STATES`](https://reksstudio.github.io/options/SI_REKS_REPORT_STATES.md) replaces the option that set the number of printed states.
* TRAH is a second-order solver over all orbital rotations with relaxed FONs and runs for the whole SCF ([`REKS_USE_TRAH`](https://reksstudio.github.io/options/REKS_USE_TRAH.md)); GVB-DIIS starts from the level-shifted burn-in only ([The three engines](https://reksstudio.github.io/manual/run-control/index.md#engines)).
* Configurations that differ only in the state of their closed pairs form a family with its own FONs ([FON set and generation](https://reksstudio.github.io/manual/concepts/index.md#fon-generation)); one lower bound holds for every FON ([FON micro-solver](https://reksstudio.github.io/manual/run-control/index.md#fon-micro)). State energies of (4,4) and larger active spaces change ([SSR state energies](https://reksstudio.github.io/manual/properties/index.md#ssr-energies)).
* PCM, ddX, polarizable embedding, response sites and Python terms polarized by the ensemble or by one SI state ([Environment terms](https://reksstudio.github.io/manual/setup/index.md#environment-terms)); inter-geminal dressing of the SI Hamiltonian ([`SI_REKS_DH`](https://reksstudio.github.io/options/SI_REKS_DH.md)).
* `gradient()` and `hessian()` run finite differences only on request ([`REKS_GRAD_FD_FALLBACK`](https://reksstudio.github.io/options/REKS_GRAD_FD_FALLBACK.md), [`REKS_HESS_FD`](https://reksstudio.github.io/options/REKS_HESS_FD.md)); SCF features without a REKS form are refused before the SCF ([Required and rejected settings](https://reksstudio.github.io/manual/index.md#required-settings)).
* A restart file follows a translation or rotation of the molecule ([Restart mechanism](https://reksstudio.github.io/manual/run-control/index.md#restart)); in the 2S = 0 block of (4,4) the PPS configurations have the first indices, names are unchanged.
* State tables give the orbital transitions of the leading configurations ([SSR state energies](https://reksstudio.github.io/manual/properties/index.md#ssr-energies)); the CP-REKS solver is followed by the SCF convergence error of the target energies ([`REKS_CPREKS_CONV`](https://reksstudio.github.io/options/REKS_CPREKS_CONV.md)); Molden files beyond the SA-REKS and natural orbitals on request ([`REKS_MOLDEN_FOR`](https://reksstudio.github.io/options/REKS_MOLDEN_FOR.md)).
* Added: [`REKS_FON_MIN`](https://reksstudio.github.io/manual/run-control/index.md#fon-micro)
* Added: [`REKS_GRAD_FD_FALLBACK`](https://reksstudio.github.io/options/REKS_GRAD_FD_FALLBACK.md)
* Added: [`REKS_HESS_FD`](https://reksstudio.github.io/options/REKS_HESS_FD.md)
* Added: [`REKS_MOLDEN_FOR`](https://reksstudio.github.io/options/REKS_MOLDEN_FOR.md)
* Added: [`SI_REKS_DH`](https://reksstudio.github.io/options/SI_REKS_DH.md)
* Added: [`SI_REKS_DH_ROOTS`](https://reksstudio.github.io/options/SI_REKS_DH_ROOTS.md)
* Added: [`SI_REKS_DH_SOURCE`](https://reksstudio.github.io/options/SI_REKS_DH_SOURCE.md)
* Added: [`SI_REKS_ENV_STATE`](https://reksstudio.github.io/options/SI_REKS_ENV_STATE.md)
* Added: [`SI_REKS_REPORT_STATES`](https://reksstudio.github.io/options/SI_REKS_REPORT_STATES.md)
* Removed: `REKS_DIIS_ACTIVATION`
* Removed: `REKS_DIIS_CFM_ACTIVATION_GORB`
* Removed: `REKS_DIIS_GUARD_LANDING_TOLERANCE`
* Removed: `REKS_DIIS_MON_SUPPRESS_WINDOW`
* Removed: `REKS_DIIS_MON_VERDICT_RHO`
* Removed: `REKS_DIIS_MON_VERDICT_STREAK`
* Removed: `REKS_FON_MICRO_BOUND_MARGIN`
* Removed: `REKS_GVB_ROBUST_VERDICT`
* Removed: `SI_REKS_FON_BOUND_MARGIN`
* Removed: `SI_REKS_PRINT_STATES`

### Psi4 `e95c2d234`, 2026-10-19

* A pair keeps its orbitals in their slots when its FON crosses 1, so the printed n_a can be below 1 ([§11](https://reksstudio.github.io/manual/run-control/index.md#fons)).
* Performance optimization of SI: catalog reading, FON relaxation, overlap blocks, Davidson multiply; memory optimization of SI.

### Psi4 `72ce4d58b`, 2026-10-17

* Property headers name their switches in brackets, e.g. `[DIPOLE]`, `[SUMMARY]`; several blocks are renamed, natural orbitals print before the transitions, `State analysis` is alphabetical ([Print order](https://reksstudio.github.io/manual/properties/index.md#print-order), [`SI_REKS_ANALYSIS`](https://reksstudio.github.io/options/SI_REKS_ANALYSIS.md)); the CT columns are `CT`, `PR_h`, `PR_e`, `PR` ([Fragment charge-transfer descriptors](https://reksstudio.github.io/manual/properties/index.md#fragment-ct)).
* `State summary` lists the three largest weights ≥ 1 % per state, then every further one > 20 %; the overlap pairs under `Adiabatic states` print from level 3 ([SSR state energies](https://reksstudio.github.io/manual/properties/index.md#ssr-energies), [`REKS_REPORT_LEVEL`](https://reksstudio.github.io/options/REKS_REPORT_LEVEL.md)).
* Davidson: search space min(r, max(40, 16k)), start vectors and preconditioner from the P space, Jacobi–Davidson corrections; with the default counts the shipped catalogs solve the whole space ([SI eigensolver](https://reksstudio.github.io/manual/concepts/index.md#si-solver), [SI Davidson solver](https://reksstudio.github.io/manual/properties/index.md#si-davidson)).

### Psi4 `bd0fb43ef`, 2026-10-15

* Each SI cassette is solved by LAPACK (every root) or by block Davidson (the lowest roots), [`SI_REKS_SOLVER`](https://reksstudio.github.io/options/SI_REKS_SOLVER.md); on a Davidson cassette a count -1 means the 50 lowest roots ([SI eigensolver](https://reksstudio.github.io/manual/concepts/index.md#si-solver), [SI Davidson solver](https://reksstudio.github.io/manual/properties/index.md#si-davidson)).
* [`SI_REKS_GRAD`](https://reksstudio.github.io/options/SI_REKS_GRAD.md), [`SI_REKS_NAC`](https://reksstudio.github.io/options/SI_REKS_NAC.md), [`SI_REKS_PROPERTY_FOR`](https://reksstudio.github.io/options/SI_REKS_PROPERTY_FOR.md) and [`SI_REKS_STORE_STATES`](https://reksstudio.github.io/options/SI_REKS_STORE_STATES.md) take one entry per SI cassette in the spin order of [`SI_REKS_2SPIN`](https://reksstudio.github.io/options/SI_REKS_2SPIN.md) (spin groups as listed there, cassettes of a group in their [`SI_REKS_CONFIGS`](https://reksstudio.github.io/options/SI_REKS_CONFIGS.md) order); the printed K stays in ascending 2S ([Cassette order](https://reksstudio.github.io/manual/setup/index.md#cassette-order)).
* The SI-only FONs stay in \[m, 2 − m], m set by the SI FON bound margin ([SI-only FONs](https://reksstudio.github.io/manual/concepts/index.md#si-only-fons), [FON micro-solver](https://reksstudio.github.io/manual/run-control/index.md#fon-micro)).
* Added: [`SI_REKS_DAVIDSON_R_CONVERGENCE`](https://reksstudio.github.io/options/SI_REKS_DAVIDSON_R_CONVERGENCE.md)
* Added: `SI_REKS_FON_BOUND_MARGIN`
* Added: [`SI_REKS_SOLVER`](https://reksstudio.github.io/options/SI_REKS_SOLVER.md)

### Psi4 `d40267fc2`, 2026-10-13

* One-electron SI couplings are Slater–Condon elements over the Fock matrices of the microstates, the bra/ket mean for an excitation ([SI Hamiltonian and overlap](https://reksstudio.github.io/manual/concepts/index.md#si-hamiltonian)); SSR energies and state properties follow from them.
* SI gradients and NAC are analytic with meta-GGA functionals ([Nuclear gradients of SSR states](https://reksstudio.github.io/manual/properties/index.md#state-gradient), [Nonadiabatic coupling vectors](https://reksstudio.github.io/manual/properties/index.md#nac)); Laplacian-dependent meta-GGAs are rejected with an input error.
* NTO holes, NDOs, state natural orbitals and EKT eigenvectors are in a canonical basis of each degenerate span ([Natural transition orbitals](https://reksstudio.github.io/manual/properties/index.md#nto), [Natural orbitals and occupations of the active space](https://reksstudio.github.io/manual/properties/index.md#natural-orbitals)).

### Psi4 `b275f4294`, 2026-10-11
