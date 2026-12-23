# Learn — REKS Studio

HTML: <https://reksstudio.github.io/learn/>

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

Learn

# REKS Studio — Learn

## Run it now {#run-now}

1. Install REKS Studio: [Documentation, Install](https://reksstudio.github.io/docs/index.md#install).
2. Download [`first_c2h4_90.py`](https://reksstudio.github.io/inputs/first_c2h4_90.py.txt), twisted ethylene, and run its two stages:

```bash
python first_c2h4_90.py rks    # seed orbitals
python first_c2h4_90.py reks   # REKS(2,2) from them
```

3. What it computed: [P2. Broken π bond](https://reksstudio.github.io/learn/path/p2/index.md#p2).

## Learn {#learn}

The path, one new idea per step:

| Step | Question | New idea |
| - | - | - |
| [P1. One pair](https://reksstudio.github.io/learn/path/p1/index.md#p1) | What happens to one electron pair when a bond stretches? | FONs of a pair |
| [P2. Broken π bond](https://reksstudio.github.io/learn/path/p2/index.md#p2) | Can a bond break without stretching? | SA ensemble and SSR states |
| [P3. Seed orbitals](https://reksstudio.github.io/learn/path/p3/index.md#p3) | Where did the two orbitals come from? | seed orbitals and the solution checks |
| [P4. Two pairs](https://reksstudio.github.io/learn/path/p4/index.md#p4) | With two bonds, which orbitals pair? | pairing schemes and the window |
| [P5. Spin states](https://reksstudio.github.io/learn/path/p5/index.md#p5) | Where is the triplet? | spin manifolds from one SCF |
| [P6. Forces](https://reksstudio.github.io/learn/path/p6/index.md#p6) | What are the forces on the atoms in a state? | gradients and couplings |

Branches: [Spin manifolds and J](https://reksstudio.github.io/learn/branch/spin/index.md#branch-spin) · [State properties](https://reksstudio.github.io/learn/branch/properties/index.md#branch-properties) · [Optimization and dynamics](https://reksstudio.github.io/learn/branch/dynamics/index.md#opt-dynamics) · [Solvers and control](https://reksstudio.github.io/learn/branch/solvers/index.md#branch-solvers) · [Environment, engines and files](https://reksstudio.github.io/learn/branch/environment/index.md#branch-environment).

## I want to… {#tasks}

| Task | How |
| - | - |
| TDDFT, nroots, roots, excited states | states come from the SI cassette — [SI cassette](https://reksstudio.github.io/learn/concepts/index.md#si-cassette) · [SI cassettes](https://reksstudio.github.io/learn/reference/index.md#si-cassettes) |
| excitation energy, vertical excitation | the state table of each cassette — [SSR state energies](https://reksstudio.github.io/learn/reference/properties/index.md#ssr-energies) |
| broken symmetry, UKS, diradical, biradical | one broken pair: REKS(2,2) — [P2. Broken π bond](https://reksstudio.github.io/learn/path/p2/index.md#p2) |
| CI | conical intersection or configuration interaction — [Conical-intersection topography](https://reksstudio.github.io/learn/reference/properties/index.md#ci-topography) · [SI Hamiltonian and overlap](https://reksstudio.github.io/learn/concepts/index.md#si-hamiltonian) |
| CASSCF, CAS, CASCI | a product of geminals is GVB, not CAS — [Coupling Δ and factor f](https://reksstudio.github.io/learn/concepts/index.md#coupling) |
| MECI, minimum-energy conical intersection, crossing point | S0/S1 MECI with DL-FIND — [S0/S1 MECI of ethylene with DL-FIND](https://reksstudio.github.io/learn/branch/dynamics/index.md#case-meci-c2h4) |
| FSSH, surface hopping, nonadiabatic dynamics | PyUNIxMD trajectories — [Surface hopping](https://reksstudio.github.io/learn/branch/dynamics/index.md#surface-hopping) |
| transition state, TS, saddle point | the S0 torsion TS of ethylene on the results page; optimize() searches minima — [Check the optimization](https://reksstudio.github.io/learn/branch/dynamics/index.md#check-optimization) · [Ethylene photochemistry](https://reksstudio.github.io/main/results/c2h4-photochemistry/index.md#ts) |
| PCM, ddX, solvent, solvation, continuum, polarizable embedding, PE | terms polarized by the SA density or by one SI state — [Environment terms](https://reksstudio.github.io/learn/reference/index.md#environment-terms) · [`SI_REKS_ENV_STATE`](https://reksstudio.github.io/learn/reference/index.md#si_reks_env_state) |
| Hessian, frequencies, vibrational analysis | finite differences on request — [`REKS_HESS_FD`](https://reksstudio.github.io/learn/reference/index.md#reks_hess_fd) |
| second-order SCF, Newton, SOSCF | the TRAH solver of REKS — [`REKS_USE_TRAH`](https://reksstudio.github.io/learn/reference/run-control/index.md#reks_use_trah) |
| cost, memory, timing | cost of REKS runs; memory of the SI solvers — [SI eigensolver](https://reksstudio.github.io/learn/concepts/index.md#si-solver) · [Cost](https://reksstudio.github.io/main/cost/index.md) |

## Look up {#look-up}

* [Find](https://reksstudio.github.io/learn/find/index.md#find): options, input errors, printed blocks, stored variables, cases, concepts
* [Active space and catalog](https://reksstudio.github.io/learn/reference/index.md#catalog): the active spaces you can run and the cases of each
* [Procedure](https://reksstudio.github.io/learn/procedure/index.md#procedure): choose pairs → seed → window → start → check
* [Input](https://reksstudio.github.io/learn/reference/index.md#input), [Guesses and restarts](https://reksstudio.github.io/learn/reference/run-control/index.md#guesses), [Reading the output](https://reksstudio.github.io/learn/reference/output/index.md#reading-output), [Properties](https://reksstudio.github.io/learn/reference/properties/index.md#properties), [Option table](https://reksstudio.github.io/learn/reference/options/index.md#option-table): every option, printed block, stored variable and property
* [Diagnose](https://reksstudio.github.io/learn/diagnose/index.md#diagnose): symptoms by the printed line or the observed value, and what to do
* [Concepts](https://reksstudio.github.io/learn/concepts/index.md#concepts): the theory, every equation

## Linked files

[inputs/first_c2h4_90.py](https://reksstudio.github.io/inputs/first_c2h4_90.py.txt)
