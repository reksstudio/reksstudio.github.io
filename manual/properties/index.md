# Output and properties — REKS Studio Manual

HTML: <https://reksstudio.github.io/manual/properties/>

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

[Manual](https://reksstudio.github.io/manual/index.md) › Output and properties

# Output and properties

Chapters 14–15 of the REKS Studio user manual

## 14. Reading the Output {#reading-output}

### Print order {#print-order}

Blocks of a `gradient()` run with every block on, at `REKS_REPORT_LEVEL` 2; an `energy()` run ends before `SI-SA-REKS analytic gradient: targets`.

| Block | Entry |
| - | - |
| `REKS Studio` | [Run report](#run-report) |
| `==> REKS Studio setup <==` | [Run report](#run-report) |
| `=> Pairing schemes (geminal orbitals) <=` | [Pairing schemes](https://reksstudio.github.io/manual/setup/index.md#pairing-schemes) |
| `=> SA pool <=` | [`SA_REKS_CONFIGS`](https://reksstudio.github.io/options/SA_REKS_CONFIGS.md) |
| `=> SI pools <=` | [`SI_REKS_CONFIGS`](https://reksstudio.github.io/options/SI_REKS_CONFIGS.md) |
| `=> State analysis [PROPERTIES] <=` | [`SI_REKS_ANALYSIS`](https://reksstudio.github.io/options/SI_REKS_ANALYSIS.md) |
| `=> Molden files [MOLDEN_WRITE, REKS_MOLDEN_FOR] <=` | [`REKS_MOLDEN_FOR`](https://reksstudio.github.io/options/REKS_MOLDEN_FOR.md) |
| `=> Gradient request <=` | [`SI_REKS_GRAD`](https://reksstudio.github.io/options/SI_REKS_GRAD.md) |
| `==> Pre-Iterations <==` | [Restart mechanism](https://reksstudio.github.io/manual/run-control/index.md#restart) |
| `==> Iterations <==` | [The three engines](https://reksstudio.github.io/manual/run-control/index.md#engines) |
| `==> REKS Geminal Delocalization <==` | [`REKS_GEMINAL_DELOC`](https://reksstudio.github.io/options/REKS_GEMINAL_DELOC.md) |
| `==> Post-Iterations <==` | [Fractional occupation numbers of the SA-REKS ensemble](#sa-fons) |
| `=> Energetics <=` | [SA-REKS ensemble energy and configuration energies](#sa-energy) |
| `=> SA-REKS energy decomposition <=` | [SA-REKS ensemble energy and configuration energies](#sa-energy) |
| `==> State interaction: setup over the union of the SI cassettes <==` | [`SI_REKS_CONFIGS`](https://reksstudio.github.io/options/SI_REKS_CONFIGS.md) |
| `=> FON optimization after the SCF <=` | [FONs of the SI-only geminals](#si-fons) |
| `==> SI Davidson solver (cassette 0) <==` | [SI Davidson solver](#si-davidson) |
| `==> State interaction: cassette 0, 18SI-3SA-REKS(4,4), 2S=0 (singlet) <==` | [`SI_REKS_CONFIGS`](https://reksstudio.github.io/options/SI_REKS_CONFIGS.md) |
| `=> SI Hamiltonian: dimension, matrix elements and eigenproblem, cassette 0 <=` | [SI Hamiltonian and overlap](#si-matrices) |
| `=> Adiabatic states, cassette 0 <=` | [SSR state energies](#ssr-energies) |
| `=> Natural occupation numbers and natural orbitals of the active space [NO_OCCUPATIONS], cassette 0 <=` | [Natural orbitals and occupations of the active space](#natural-orbitals) |
| `=> Transition dipole moments and oscillator strengths [TRANSITION_DIPOLE], cassette 0 <=` | [Transition dipole moments and length-form oscillator strengths](#transition-dipole) |
| `=> Velocity-form and magnetic transition moments, rotatory strengths [E_TDM_VEL, M_TDM], cassette 0 <=` | [Velocity-form transition moments and oscillator strengths](#transition-velocity) |
| `=> Radical character [RADICAL], cassette 0 <=` | [Radical character](#radical-character) |
| `=> Dipole moment (unrelaxed state density matrix) [DIPOLE], cassette 0 <=` | [Permanent and difference dipole moments (unrelaxed)](#permanent-dipole) |
| `=> Quadrupole moment (unrelaxed state density matrix) [QUADRUPOLE], cassette 0 <=` | [Quadrupole moments of the states (unrelaxed)](#quadrupole) |
| `=> Transition second moments [TRANSITION_QUADRUPOLE], cassette 0 <=` | [Transition second moments](#transition-second-moments) |
| `=> State and transition multipole moments of order 3 (unrelaxed state density matrix) [MULTIPOLE(3)], cassette 0 <=` | [Cartesian multipole moments of order l ≥ 3](#multipoles) |
| `=> Atomic charges (unrelaxed state density matrix) [MULLIKEN_CHARGES, LOWDIN_CHARGES], cassette 0 <=` | [Atomic charges of the states (unrelaxed)](#atomic-charges) |
| `=> Atomic spin populations (unrelaxed state spin density, M_S = S) [MULLIKEN_SPINS, LOWDIN_SPINS], cassette 1 <=` | [Atomic spin populations of the states (2S > 0)](#atomic-spins) |
| `=> Transition charges [TRANSITION_CHARGES], cassette 0 <=` | [Transition charges](#transition-charges) |
| `=> Bond indices (unrelaxed state density matrix) [MAYER_INDICES, WIBERG_LOWDIN_INDICES], cassette 0 <=` | [Bond indices of the states (unrelaxed)](#bond-indices) |
| `=> Natural transition orbitals (NTO): weights and participation ratios [NTO], cassette 0 <=` | [Natural transition orbitals](#nto) |
| `=> Exciton descriptors [EXCITON], cassette 0 <=` | [Exciton descriptors, hole and electron populations, natural difference orbitals](#exciton) |
| `=> Hole and electron populations [EXCITON], cassette 0 <=` | [Exciton descriptors, hole and electron populations, natural difference orbitals](#exciton) |
| `=> Fragments: charge-transfer descriptors [EXCITON], cassette 0 <=` | [Fragment charge-transfer descriptors](#fragment-ct) |
| `=> Fragments: hole and electron populations [EXCITON], cassette 0 <=` | [Fragment charge-transfer descriptors](#fragment-ct) |
| `=> Fragment diabatic couplings F1 - F2 [FRAGMENT_COUPLINGS], cassette 0 <=` | [Fragment couplings (FCD, FED, FSD)](#fragment-couplings) |
| `==> State summary [SUMMARY] <==` | [SSR state energies](#ssr-energies) |
| `=> Alternative configuration lists <=` | [`SI_REKS_CONFIGS`](https://reksstudio.github.io/options/SI_REKS_CONFIGS.md) |
| `==> Spin-state energetics <==` | [Spin-state gaps and Heisenberg J](#spin-state-energetics) |
| `==> Coupled-perturbed REKS (CP-REKS, Z-vector) solver <==` | [`REKS_CPREKS_CONV`](https://reksstudio.github.io/options/REKS_CPREKS_CONV.md) |
| `==> CP-REKS: SCF convergence error of the target energies <==` | [`REKS_CPREKS_CONV`](https://reksstudio.github.io/options/REKS_CPREKS_CONV.md) |
| `==> Relaxed properties [SI_REKS_PROPERTY_FOR], cassette 0 <==` | [Relaxed dipole, quadrupole and atomic charges](#relaxed-properties) |
| `=> Dipole moment (relaxed density matrix P^r), cassette 0 <=` | [Relaxed dipole, quadrupole and atomic charges](#relaxed-properties) |
| `=> Quadrupole moment (relaxed density matrix P^r), cassette 0 <=` | [Relaxed dipole, quadrupole and atomic charges](#relaxed-properties) |
| `=> Atomic charges (relaxed density matrix P^r), cassette 0 <=` | [Relaxed dipole, quadrupole and atomic charges](#relaxed-properties) |
| `==> Ionization energies (EKT) and Dyson orbitals [REKS_EKT], cassette 0 <==` | [EKT ionization energies, pole strengths and Dyson orbitals of SI states](#ekt-states) |
| `==> Summary of the energy phase <==` | [Files](#files) |
| `==> SI-SA-REKS analytic gradient: targets <==` | [Nuclear gradients of SSR states](#state-gradient) |
| `==> Gradient of S1, cassette 0 <==` | [Nuclear gradients of SSR states](#state-gradient) |
| `==> NAC S1/S2, cassette 0 <==` | [Nonadiabatic coupling vectors](#nac) |
| `==> Conical-intersection (CI) topography S1/S2 (cassette 0), E(S2) - E(S1) = 4.092e-03 Eh <==` | [Conical-intersection topography](#ci-topography) |
| `==> Returned gradient <==` | [Nuclear gradients of SSR states](#state-gradient) |

### Run report {#run-report}

At the default `REKS_REPORT_LEVEL` 2 ([`REKS_REPORT_LEVEL`](https://reksstudio.github.io/options/REKS_REPORT_LEVEL.md)) the REKS part of the output opens with the banner and the setup block:

```log
=========================================================================

                               REKS Studio

            Spin-Restricted Ensemble-referenced Kohn-Sham DFT
    State-Averaged (SA-REKS) and State-Interaction (SI-SA-REKS = SSR)

           Konstantin Komarov, Michael Filatov, Seung Kyu Min

 Ulsan National Institute of Science and Technology (UNIST), South Korea

=========================================================================
```

```log
==> REKS Studio setup <==

    SA ensemble           REKS(4,4), 2S=0 (singlet)
    SI cassettes          2S = 0, 2 (SI pools)
    Active space          4 electrons in 4 orbitals, 6 doubly occupied core orbitals
    Active MO indices     7A(a), 8A(b), 9A(c), 10A(d)
    Orbital solver        GVB-DIIS (ORBITAL), level shift 0.60 Eh, adaptive (decreases as the SCF stabilizes)
    FON solver            projected Newton, interpolation delta 0.40
    XC evaluation         exchange {GGA_X_B88 x 0.5}, correlation {GGA_C_LYP x 1.0}, exact exchange x 0.50
```

Check the core count and `Active MO indices` ([Check the solution](https://reksstudio.github.io/manual/first-calculation/index.md#check-solution)). The blocks that follow: [Print order](#print-order). Output fragments are verbatim from runs of this build: C₂H₄ REKS(4,4), BH\&HLYP/6-31G(d), cassettes 2S = 0 and 2, for most blocks; linear H₄ REKS(4,4) for the narrower tables.

### Report level {#report-level}

#### `REKS_REPORT_LEVEL` {#reks_report_level}

Verbosity of the REKS output, 1–5: from the SCF trace and energetics up to per-iteration solver traces and intermediate matrices.

Type: int (1–5)

Default: `2`

```python
"reks_report_level": 4,
```

* Selects which REKS blocks appear: the numbers of the run are printed at level 2; levels 3–5 add counters, solver traces and intermediate matrices.

#### `REKS_MOLDEN_FOR` {#reks_molden_for}

Molden file families written with `MOLDEN_WRITE` besides the SA-REKS orbitals: natural, transition, difference, Dyson orbitals.

Type: array

Default: `NO`

```python
"reks_molden_for": ["NO", "NTO"],
```

```log
=> Molden files [MOLDEN_WRITE, REKS_MOLDEN_FOR] <=

   MOLDEN_WRITE            SA-REKS orbitals, <stem>.molden; every file below needs it
   NO                      natural orbitals of the stored states, <stem>.no.<state>_cassette<e>.molden
   N̶T̶O̶                     natural transition orbitals of the stored state pairs, <stem>.nto.<I>-<J>_cassette<e>.molden
   N̶D̶O̶                     natural difference orbitals of the stored state pairs, <stem>.ndo.<I>-<J>_cassette<e>.molden
   D̶Y̶S̶O̶N̶                   Dyson orbitals of the EKT states, <stem>.dyson.<state>.molden
```

* Families `NO`, `NTO`, `NDO`, `DYSON` as in [Files](#files); `ALL`: every one; `[]`: none.
* Number of files: `NO` one per stored state, `NTO` and `NDO` one per pair of stored states of a cassette (16 states: 120 pairs), limited by [`SI_REKS_STORE_STATES`](https://reksstudio.github.io/options/SI_REKS_STORE_STATES.md); `DYSON` one per state with EKT, e.g. `<prefix>.dyson.S1_cassette0.molden`.
* A family is written when its data are computed: `NO` needs `NO_OCCUPATIONS`, `NTO` the block `NTO`, `NDO` the block `EXCITON` of `SI_REKS_ANALYSIS`, `DYSON` needs `REKS_EKT`; `NO`, `NTO`, `NDO` also a stored state ([`SI_REKS_STORE_STATES`](https://reksstudio.github.io/options/SI_REKS_STORE_STATES.md)). The option computes nothing itself; a family without data is named in the summary: `REKS_MOLDEN_FOR NTO: not written; requires …`.
* Given in the input without `MOLDEN_WRITE`, it switches `MOLDEN_WRITE` on; `MOLDEN_WRITE` false in the input writes no file.

Blocks added at each level; each level prints everything of the levels below. Output lines: one `gradient()` run of H₄ REKS(4,4) with two cassettes, NAC, relaxed properties, EKT and Molden files.

| Level | Adds | Lines |
| - | - | - |
| 1 | `Pre-Iterations`, `Iterations`, `Post-Iterations` (final energy), `Energetics`; the summary of files (`MOLDEN_WRITE`); `CP-REKS: SCF convergence error …`; `Returned gradient` | 334 |
| 2 (default) | Every other block of [Print order](#print-order) (the CP-REKS solver at Psi4 `PRINT` ≥ 1); `REKS Geminal Delocalization` ([`REKS_GEMINAL_DELOC`](https://reksstudio.github.io/options/REKS_GEMINAL_DELOC.md)); orbital energies with the FONs in `Post-Iterations` | 1008 |
| 3 | `XC evaluation … per string … per key` in the setup; `FONs per family`; Hamiltonian counters (`coupled`/`zero`, `Terms`, `Reuse`) and the `Off-diagonal channel` table; under `Adiabatic states` the overlap S_ij / sqrt(S_ii S_jj) of configuration pairs listed in one row; EKT `dropped eigenvalues` and the Dyson MO matrix; `[REKS-GRAD]` `C_eff` per microstate and Psi4 per-channel gradient terms; `==> References <==` | 1352 |
| 4–5 | 4: `REKS Memory Footprint`, `Run diagnostics`, per-iteration solver traces (`[GVB-FON]`, `[ORB-DIIS]`, `[TRAH]`, `[LEVEL_SHIFT]`, …), `CP-REKS Z-Vector Profile`; the SI matrices and the `Consistency` line ([SI Hamiltonian and overlap](#si-matrices)), `Microstate energies (sorted by energy)`, `Fractional Occupation Numbers (active orbitals)`, `Lagrangian eps_pq and ERI (pq\|st)`; the Davidson trace ([SI Davidson solver](#si-davidson)). 5: matrices and microstate energies of every SCF iteration | 2645; 5303 |

Level 3 also stores the arrays over the configurations: coefficients ([SSR eigenvectors and Chirgwin–Coulson weights](#ssr-composition)), Hamiltonian and overlap ([SI Hamiltonian and overlap](#si-matrices)), 1-RDMs ([Active one-particle density matrices](#active-rdm)). Levels 4–5 grow with the active space and the cassette dimension.

### Variable names {#variable-names}

All variables are set on the wavefunction and copied to the global (core) variables at the end of `energy()` and `gradient()`.

| Pattern | Holds | Example |
| - | - | - |
| `SA-REKS …`, `REKS …` | the SA ensemble and the run | `SA-REKS WEIGHTS` |
| `SSR … (IN CASSETTE <e>)` | all states or pairs of cassette e | `SSR TOTAL ENERGIES (IN CASSETTE 1)` |
| `SSR ROOT <n> (IN CASSETTE <e>) …` | state n of cassette e, n from 0 | `SSR ROOT 1 (IN CASSETTE 0) TOTAL GRADIENT` |
| `SSR ROOT <I> (IN CASSETTE <e>) -> ROOT <J> (IN CASSETTE <e>) …` | a pair of states | `SSR ROOT 0 -> ROOT 1 NONADIABATIC COUPLING` |
| `… (IN SPIN SECTOR <2S>)` | FONs and ensemble EKT of manifold 2S | `SA-REKS FON (IN SPIN SECTOR 0)` |

The cassette index e counts from 0 in ascending 2S ([Cassette order](https://reksstudio.github.io/manual/setup/index.md#cassette-order)). For cassette 0 the names exist also without `(IN CASSETTE 0)`, for the lowest manifold without the spin sector. Orbitals, AO matrices and arrays over the configurations have the full name only; the entries below write it out for them and give the short name for the rest.

### Files {#files}

| File | Content |
| - | - |
| `<prefix>.molden` | SA-REKS orbitals; `Occup` of the active MOs = FONs of set n |
| `<prefix>.no.<label>_cassette<e>.molden` | natural orbitals of a state (`NO`) |
| `<prefix>.nto.<label I>-<label J>_cassette<e>.molden` | natural transition orbitals of a pair (`NTO`) |
| `<prefix>.ndo.<label I>-<label J>_cassette<e>.molden` | natural difference orbitals of a pair (`NDO`) |
| `<prefix>.dyson.<label>_cassette<e>.molden` | Dyson orbitals of a state (`DYSON`) |

`MOLDEN_WRITE` true writes the first two families; [`REKS_MOLDEN_FOR`](https://reksstudio.github.io/options/REKS_MOLDEN_FOR.md) names the families to write. State labels such as `S1`, `T2`; `<prefix>` = `WRITER_FILE_LABEL` when set, else the output file name without extension followed by `.<molecule name>` for a named molecule. With `MOLDEN_WRITE` the run ends with a summary of the files written (`Summary` in `energy()`, `Summary of the energy phase` in `gradient()`, at every report level):

```log
==> Summary of the energy phase <==

    Files: Molden, directory .:
      SA-REKS orbitals; Occup of the active MOs = FONs of set n, not natural occupations
        test_reks44_all.reks44.molden
      REKS_MOLDEN_FOR NO: not written; requires SI_REKS_ANALYSIS NO_OCCUPATIONS and SI_REKS_STORE_STATES > 0
      REKS_MOLDEN_FOR NTO: not written; requires SI_REKS_ANALYSIS NTO and SI_REKS_STORE_STATES >= 2
      REKS_MOLDEN_FOR NDO: not written; requires SI_REKS_ANALYSIS EXCITON and SI_REKS_STORE_STATES >= 2
      Dyson orbitals
        test_reks44_all.reks44.dyson.S1_cassette0.molden
        test_reks44_all.reks44.dyson.S2_cassette0.molden
```

## 15. Properties {#properties}

Unrelaxed properties (`SI_REKS_ANALYSIS`) use the densities ρ<sup>(IJ)</sup> = ⟨I|Ê<sub>pq</sub>|J⟩ of the SSR states in the SA-REKS orbitals; relaxed properties use the relaxed density P<sup>r</sup> of the states named in `SI_REKS_PROPERTY_FOR` ([Unrelaxed and relaxed densities](https://reksstudio.github.io/manual/concepts/index.md#densities)). ρ<sup>(IJ)</sup> is spin-summed and active (MO coefficients C<sub>a</sub>); core density D<sup>c</sup>.

### Rules for all entries {#rules-for-all-entries}

* Tables are printed at `REKS_REPORT_LEVEL` ≥ 2 unless an entry states otherwise.
* A block with default "off" is computed when `SI_REKS_ANALYSIS` names it ([`SI_REKS_ANALYSIS`](https://reksstudio.github.io/options/SI_REKS_ANALYSIS.md)). "SI present" = at least one SI cassette with configurations, the default when `SI_REKS_CONFIGS` is absent; an all-empty `SI_REKS_CONFIGS` turns it off.
* Transition quantities are computed for pairs I \< J within one cassette and printed when at least 2 states are printed; per-state and pair tables are bounded by `SI_REKS_REPORT_STATES`.
* Variables of the `SI_REKS_ANALYSIS` blocks exist only for the states stored by `SI_REKS_STORE_STATES`; `SSR TOTAL ENERGIES (IN CASSETTE e)` holds every physical root (on the Davidson path the computed roots, [SI eigensolver](https://reksstudio.github.io/manual/concepts/index.md#si-solver)); gradients, couplings, relaxed properties and EKT are stored whenever their block runs.
* The `=>` sub-block headers of a cassette carry `, cassette e`; with a single SI cassette that suffix is absent. The `==>` headers (`State interaction: cassette e`, `Relaxed properties`, EKT of the states, `Gradient of`, `NAC`, CI topography) always name the cassette.
* A property header names in brackets the switches of its block: the `SI_REKS_ANALYSIS` names of the block that are on, all of them when none is on (`[MULLIKEN_CHARGES, LOWDIN_CHARGES]`), or the option (`[SI_REKS_PROPERTY_FOR]`, `[REKS_EKT]`).
* The sign of a phase-odd quantity (transition dipole, velocity and magnetic moments, transition multipoles and charges, NAC vectors and their sum over atoms, g̃ and h̃ of the CI topography, FCD/FED couplings, NTO particles) follows the signs of the SA-REKS orbitals and is arbitrary between runs; moduli, f, |d|, R<sub>len</sub> and R<sub>vel</sub> agree. Within one run all quantities share one phase (Σ<sub>A</sub> d<sub>A</sub> = −p<sub>IJ</sub>).

### Summary {#summary}

| Property | Switch | Default | Printed |
| - | - | - | - |
| [SA-REKS ensemble energy and configuration energies](#sa-energy) | every REKS run | | yes |
| [Fractional occupation numbers of the SA-REKS ensemble](#sa-fons) | every REKS run | | yes |
| [SCF convergence](#convergence-quality) | every REKS run; TRAH counts: `REKS_USE_TRAH` true | | yes |
| [FONs of the SI-only geminals](#si-fons) | SI present | | yes |
| [SI Davidson solver](#si-davidson) | a cassette solved by Davidson (`SI_REKS_SOLVER`) | | yes |
| [SSR state energies](#ssr-energies) | SI present | | yes |
| [SSR eigenvectors and Chirgwin–Coulson weights](#ssr-composition) | SI present | | yes |
| [SI Hamiltonian and overlap](#si-matrices) | SI present | | yes |
| [Orbitals of the SI step](#si-orbitals) | SI present | | no |
| [Transition dipole moments and length-form oscillator strengths](#transition-dipole) | `SI_REKS_ANALYSIS` `TRANSITION_DIPOLE` | always | yes |
| [Velocity-form transition moments and oscillator strengths](#transition-velocity) | `SI_REKS_ANALYSIS` `E_TDM_VEL` | on | yes |
| [Magnetic transition moments and rotatory strengths](#transition-magnetic) | `SI_REKS_ANALYSIS` `M_TDM` | on | yes |
| [Natural orbitals and occupations of the active space](#natural-orbitals) | `SI_REKS_ANALYSIS` `NO_OCCUPATIONS` | always | yes |
| [Radical character](#radical-character) | `SI_REKS_ANALYSIS` `RADICAL` | off | yes |
| [Permanent and difference dipole moments (unrelaxed)](#permanent-dipole) | `SI_REKS_ANALYSIS` `DIPOLE` (or `MULTIPOLE(n)`) | off | yes |
| [Quadrupole moments of the states (unrelaxed)](#quadrupole) | `SI_REKS_ANALYSIS` `QUADRUPOLE` (or `MULTIPOLE(n)`, n ≥ 2) | off | yes |
| [Transition second moments](#transition-second-moments) | `SI_REKS_ANALYSIS` `TRANSITION_QUADRUPOLE` (or `MULTIPOLE(n)`, n ≥ 2) | off | yes |
| [Cartesian multipole moments of order l ≥ 3](#multipoles) | `SI_REKS_ANALYSIS` `MULTIPOLE(n)`, n ≥ 3 | off | yes |
| [Atomic charges of the states (unrelaxed)](#atomic-charges) | `SI_REKS_ANALYSIS` `MULLIKEN_CHARGES` / `LOWDIN_CHARGES` | off | yes |
| [Atomic spin populations of the states (2S > 0)](#atomic-spins) | `SI_REKS_ANALYSIS` `MULLIKEN_SPINS` / `LOWDIN_SPINS` | off | yes |
| [Transition charges](#transition-charges) | `SI_REKS_ANALYSIS` `TRANSITION_CHARGES` | off | yes |
| [Bond indices of the states (unrelaxed)](#bond-indices) | `SI_REKS_ANALYSIS` `MAYER_INDICES` / `WIBERG_LOWDIN_INDICES` | off | yes |
| [Natural transition orbitals](#nto) | `SI_REKS_ANALYSIS` `NTO` | off | yes |
| [Exciton descriptors, hole and electron populations, natural difference orbitals](#exciton) | `SI_REKS_ANALYSIS` `EXCITON` | off | yes |
| [Fragment charge-transfer descriptors](#fragment-ct) | `SI_REKS_ANALYSIS` `EXCITON` | off | yes |
| [Fragment couplings (FCD, FED, FSD)](#fragment-couplings) | `SI_REKS_ANALYSIS` `FRAGMENT_COUPLINGS` | on | yes |
| [Active one-particle density matrices](#active-rdm) | `SI_REKS_ANALYSIS` `DENSITIES`; diabatic: `REKS_REPORT_LEVEL` ≥ 3 | on | no |
| [Relaxed dipole, quadrupole and atomic charges](#relaxed-properties) | `SI_REKS_PROPERTY_FOR` lists the state | off | yes |
| [Bond indices of the relaxed density](#relaxed-bond-indices) | `SI_REKS_PROPERTY_FOR` lists the state | off | no |
| [EKT ionization energies, pole strengths and Dyson orbitals of SI states](#ekt-states) | `REKS_EKT` true and `SI_REKS_PROPERTY_FOR` lists the state | off | yes |
| [EKT ionization energies of the SA-REKS ensemble](#ekt-ensemble) | `REKS_EKT` true and no state listed in `SI_REKS_PROPERTY_FOR` | off | yes |
| [Nuclear gradients of SSR states](#state-gradient) | `SI_REKS_GRAD` names the root | off | yes |
| [Nuclear gradient of the SA-REKS ensemble](#sa-gradient) | `gradient()` with `SI_REKS_GRAD` and `SI_REKS_NAC` not set | | yes |
| [Nonadiabatic coupling vectors](#nac) | `SI_REKS_NAC` lists the pair or `ALL` | off | yes |
| [Conical-intersection topography](#ci-topography) | `SI_REKS_NAC` lists the pair | off | yes |
| [Spin-state gaps and Heisenberg J](#spin-state-energetics) | SI cassettes on at least 2 spin manifolds | | yes |

### SCF {#scf}

#### SA-REKS ensemble energy and configuration energies {#sa-energy}

Weighted sum of the energies E<sub>X</sub> of the SA-pool configurations, with the weights w<sub>X</sub> of `SA_REKS_WEIGHTS`.

On: every REKS run

Units: E<sub>h</sub>

$$
E_{\mathrm{SA}} = \sum_X w_X E_X
$$

```log
=> Energetics <=

 Nuclear Repulsion Energy =             25.1844817236300855
 One-Electron Energy =                -153.5867652849219951
 Two-Electron Energy =                  56.4995948645961974
 DFT Exchange-Correlation Energy =      -6.2238541886750687
 Empirical Dispersion Energy =           0.0000000000000000
 VV10 Nonlocal Energy =                  0.0000000000000000
 Total Energy =                        -78.1265428853707817
```

```log
=> SA-REKS energy decomposition <=

   Config       SA weight       E(config) [Eh]  w_SA * E(config) [Eh]
   ------------------------------------------------------------------
   PPS1          0.333333     -78.285529090539       -26.095176363513
   OSS1          0.333333     -78.016461045255       -26.005487015085
   OSS2          0.333333     -78.077638520318       -26.025879506773
   ------------------------------------------------------------------
   E[SA-REKS]                                        -78.126542885371
```

Stored: `SCF TOTAL ENERGY`, `CURRENT REFERENCE ENERGY`, `CURRENT ENERGY` ([`SI_REKS_GRAD`](https://reksstudio.github.io/options/SI_REKS_GRAD.md)), `SA-REKS TOTAL ENERGY` (= `SCF TOTAL ENERGY`), `SA-REKS WEIGHTS`, `NUCLEAR REPULSION ENERGY`, `ONE-ELECTRON ENERGY`, `TWO-ELECTRON ENERGY`, `DFT XC ENERGY`

* The configuration energies E<sub>X</sub> are printed, not stored. `SA-REKS WEIGHTS` omits the `SA_REKS_EXTRA` members.
* `Total Energy` of `Energetics` equals `@REKS Final Energy` and the `E[SA-REKS]` row of the decomposition.

#### Fractional occupation numbers of the SA-REKS ensemble {#sa-fons}

FONs of the active orbitals of each geminal, summing to 2 per geminal (n<sub>p</sub> + n<sub>q</sub> = 2 for the geminal (p,q)), one set per FON family ([FON set and generation](https://reksstudio.github.io/manual/concepts/index.md#fon-generation)).

On: every REKS run

For: every generation with at least one active geminal in the SA ensemble

Units: electrons

```log
==> Post-Iterations <==
[...]
    Orbital energies [Eh] = diagonal of the SA-REKS coupling Fock matrix in the MO basis.
[...]
    Active, fractionally occupied (4):

      Pairing scheme 0: (a,d) & (b,c) = (7A,10A) & (8A,9A)

       7A     -0.334486  (a)    n0_a =  1.970714    m0_a =  1.970145
       8A     -0.238234  (b)    n0_b =  1.390406    m0_b =  1.389772
       9A     -0.199029  (c)    n0_c =  0.609594    m0_c =  0.610228
      10A     -0.097027  (d)    n0_d =  0.029286    m0_d =  0.029855
```

Stored: `SA-REKS FON`, `SA-REKS <L> FON` (L = M, U, V, W, X, Y, Z), `SA-REKS FON GEMINALS`, `SA-REKS <L> FON GEMINALS`, `SA-REKS FON ROOT SIGNS`, `SA-REKS <L> FON ROOT SIGNS`, each also with `(IN SPIN SECTOR <2S>)`; `REKS ACTIVE ELECTRONS`, `REKS ACTIVE ORBITALS`, `REKS INACTIVE ORBITALS`, `REKS SPIN SECTORS`, `REKS PAIRING SCHEME`

Files: `<prefix>.molden` (`MOLDEN_WRITE`): `Occup` of the active MOs = FONs of set n, not natural occupations

* No letter: generation 0; M, U, … generations 1, 2, …. One column per geminal and family (n<sub>g</sub> columns). FON arrays: 1 × n<sub>g</sub>, the free FON n<sub>p</sub>; the other is n<sub>q</sub> = 2 − n<sub>p</sub>. GEMINALS arrays: 4 × n<sub>g</sub>, pairing scheme (row 0), active orbitals p, q counted from 0 (rows 1, 2), family root (row 3). ROOT SIGNS arrays: 2 × n<sub>g</sub>, signs (+, −) of √n<sub>p</sub>, √n<sub>q</sub> in Φ<sub>0</sub> ([Geminals](https://reksstudio.github.io/manual/concepts/index.md#geminals)).
* Without `(IN SPIN SECTOR <2S>)` the name holds the lowest manifold of the run.
* Check: the active set ([Check the solution](https://reksstudio.github.io/manual/first-calculation/index.md#check-solution)); `2.000000`/`0.000000` lie at the bound ([FON pinned at a bound, symmetry-broken charges](https://reksstudio.github.io/manual/diagnose/index.md#diag-fon-pinned)).

#### SCF convergence {#convergence-quality}

Norm of the SA-REKS orbital gradient at the last SCF iteration and that norm divided by the number of MOs, the quantity compared with `D_CONVERGENCE` ([The three engines](https://reksstudio.github.io/manual/run-control/index.md#engines)); counts of the second-order solver.

* **On:** every REKS run; TRAH counts: `REKS_USE_TRAH` true

* **Units:** a.u. (gradient norms); counts

* **Stored:** `REKS ORBITAL GRADIENT NORM`, `REKS ORBITAL GRADIENT RMS`; `REKS TRAH POINTS`, `REKS TRAH REJECTED POINTS`, `REKS TRAH PRODUCTS`; `SCF ITERATIONS`

- The gradient is the column `|g|_F/nmo` of `Iterations`.
- TRAH counts: orbital points evaluated, points rejected, products with the orbital Hessian ([`REKS_USE_TRAH`](https://reksstudio.github.io/options/REKS_USE_TRAH.md)).

### SI states {#si-states}

#### FONs of the SI-only geminals {#si-fons}

FONs of geminals that enter only SI configurations, optimized after the SCF at fixed SA-REKS orbitals ([SI-only FONs](https://reksstudio.github.io/manual/concepts/index.md#si-only-fons)).

On: SI present

For: SI configurations with geminals absent from the SA ensemble

Units: electrons

```log
=> FON optimization after the SCF <=

   Set     Geminals  Iterations      Residual
   ------------------------------------------
   n              2          15       9.1e-11
   m              2          12       1.4e-14
   mt1            4          19       1.1e-14
   ------------------------------------------

   Scheme  Geminal     n                   m                   mt1
   -----------------------------------------------------------------------------
        0  (a,d)       1.970714/0.029286*  1.970145/0.029855*  1.970620/0.029380
        0  (b,c)       1.390406/0.609594*  1.389772/0.610228*  1.388723/0.611277
        1  (a,c)       2.000000/0.000000   2.000000/0.000000   2.000000/0.000000
        1  (b,d)       1.998088/0.001912   1.999782/0.000218   1.999779/0.000221
   -----------------------------------------------------------------------------
   FONs of the configuration families without SA members, optimized after the SCF at fixed SA orbitals;
   a geminal counts once per family.
   Iterations = largest number of Newton iterations of a configuration family;
   Residual = largest first-order optimality residual.
   Second table: n_p/n_q of each geminal (p,q) per FON set; * = SA geminal, optimized in the SCF.
```

Stored: `SSR FON`, `SSR <L> FON`, `SSR FON GEMINALS`, `SSR <L> FON GEMINALS`, `SSR FON ROOT SIGNS`, `SSR <L> FON ROOT SIGNS`, each also with `(IN SPIN SECTOR <2S>)`

* Layout as in [Fractional occupation numbers of the SA-REKS ensemble](#sa-fons). One set of arrays per manifold with a cassette, over every geminal and family of the manifold, SA geminals included.
* Read the `Residual` column. Geminals without `*` printed as `2.000000/0.000000` lie at the bound, as scheme 1 `(a,c)` above; compare the same columns between runs.

#### SI Davidson solver {#si-davidson}

Convergence of the Davidson eigensolver of each cassette it solves ([SI eigensolver](https://reksstudio.github.io/manual/concepts/index.md#si-solver)): roots computed, residual per iteration, operator applications.

On: a cassette solved by Davidson (`SI_REKS_SOLVER`)

Units: E<sub>h</sub> (residuals); s (time)

```log
==> SI Davidson solver (cassette 0) <==

    Roots                 7 (3 requested + 4 margin) of 115
    Convergence           1.000e-12

    Iter      Mean |R|       Max |R|   Remain   Applications   Time [s]
    -------------------------------------------------------------------
       1     8.721e-16     1.177e-15        0              8       0.01
    -------------------------------------------------------------------
    7 roots converged in 1 iterations, 22 operator applications.
[...]
    Computed states       7 of 115 (lowest roots, Davidson)
```

* One block per Davidson cassette, before the cassette blocks. Fragment: hexatriene REKS(6,6), 3 stored and printed states; P is the whole space, the 7 start vectors are exact, one iteration converges (8 start + 2 × 7 verification products). With the default 10 stored states: `Roots 115 (whole space, 10 requested)`.
* `Roots`: k (requested + margin) of r, or `k (whole space, n requested)` when the search space reaches r. Mean |R| and Max |R|: residual norms of the roots still above `Convergence`, or of all roots once none remains; `Remain`: their number; `Applications`: cumulative products A·x up to that row, one per vector; a verification adds two per root, counted from the next row and in the closing line.
* A root stalled at its rounding level adds the line `n root(s) closed at the roundoff floor (max |R| = …, max phi = …)`.
* `REKS_REPORT_LEVEL` ≥ 4 adds a line per subspace collapse, `SI Davidson: n collapses, shift … Eh`, `P space: m = … columns; rows read: … configurations` (the p of [SI eigensolver](https://reksstudio.github.io/manual/concepts/index.md#si-solver); not for the whole space), per root E, |r| and φ, the `apply calls` counts and the CSR passes.

#### SSR state energies {#ssr-energies}

Eigenvalues of the SI eigenproblem of each cassette after removal of the overlap null modes ([SI Hamiltonian and overlap](https://reksstudio.github.io/manual/concepts/index.md#si-hamiltonian)); states ordered by energy, root index 0-based.

On: SI present

For: every physical root of every SI cassette with at least one configuration, independent of `SI_REKS_STORE_STATES` and `SI_REKS_REPORT_STATES`; on the Davidson path the computed lowest roots ([SI eigensolver](https://reksstudio.github.io/manual/concepts/index.md#si-solver))

Units: E<sub>h</sub> (stored); E<sub>h</sub> and eV relative to the lowest state of the first SI cassette in the order of [Cassette order](https://reksstudio.github.io/manual/setup/index.md#cassette-order), S0 when that cassette is a singlet (printed)

```log
=> Adiabatic states, cassette 0 <=

   State            E [Eh]  E-E(S0) [eV]   Leading configurations (w_j in %)
   ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
   S0     -78.300443970464         0.000   PPS1(61.3); PPS2(36.8); DOSS_SPS_1(1.8) 7A(a)->9A(c), 8A(b)->10A(d)
   S1     -78.181411799600         3.239   OSS4(92.2) 8A(b)->10A(d); OSS_DES4(5.1) 7A(a)->9A(c), 8A(b),8A(b)->10A(d),10A(d); OSS3(2.5) 7A(a)->9A(c)
[...]
   ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
   w_j = c_j (S c)_j = Chirgwin-Coulson weight of configuration j in the state, sum_j w_j = 100 %;
   listed: the 3 largest |w_j| >= 0.1 %, then every further |w_j| > 5 %.
```

```log
==> State summary [SUMMARY] <==

    State            E [Eh]  E-E(S0) [eV]  E-E(S0) [kcal/mol]  lambda [nm]    f_len     Main configurations (w_j in %)
    --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    S0     -78.300443970464         0.000                0.00            -        -     PPS1(61.3); PPS2(36.8); DOSS_SPS_1(1.8) 7A(a)->9A(c), 8A(b)->10A(d)
    T1     -78.279831017158         0.561               12.93            -        -     T_PPS2(97.4) 8A(b)->9A(c); T_PPS1(2.2) 7A(a)->10A(d); T_DES1(0.3) 7A(a),7A(a)->10A(d),10A(d), 8A(b)->9A(c)
[...]
    S1     -78.181411799600         3.239               74.69        382.8  0.00000     OSS4(92.2) 8A(b)->10A(d); OSS_DES4(5.1) 7A(a)->9A(c), 8A(b),8A(b)->10A(d),10A(d); OSS3(2.5) 7A(a)->9A(c)
[...]
    --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    Printed states of the first cassette of each spin multiplicity, ordered by energy.
    lambda, f_len: - for a spin multiplicity other than S0's (no spin-orbit coupling).
    Main configurations: the 3 largest |w_j| >= 0.01 %, then every further |w_j| > 20 %.
    * = length and velocity forms differ by more than a factor of 3 (tested when f_len or f_vel > 1e-3):
    the hypervirial relation |p| = dE |mu| does not hold for these approximate states; f is qualitative only.
```

Stored: `SSR TOTAL ENERGIES` (1 × number of roots); stored states: `SSR ROOT <n> TOTAL ENERGY`, `SSR ROOT 0 -> ROOT <n> EXCITATION ENERGY`; `SSR CASSETTES` (their number), `SSR CASSETTE 2S` (1 × number of cassettes), `SSR STORED STATES`, `SSR ACTIVE ORBITALS`

* Names of the other cassettes: [Variable names](#variable-names).
* `Adiabatic states` lists every state with properties, max(`SI_REKS_REPORT_STATES`, `SI_REKS_STORE_STATES`), or an ordered root; `Leading configurations` gives every configuration except `PPS` with its orbital transitions, e.g. `DES2(39.0) 2A(b),2A(b)->3A(c),3A(c)`. In later cassettes a `ref` row repeats the lowest state of the first cassette in the order of [Cassette order](https://reksstudio.github.io/manual/setup/index.md#cassette-order) (H₂ with `si_reks_2spin` `[2, 0]`: `ref … T1 of cassette 1`).
* `State summary`, printed with two or more SI cassettes, merges the printed states of the first cassette of each multiplicity by energy.
* Check E(S0) against `@REKS Final Energy` (`E[SA-REKS]`) and the gaps between neighbouring roots: in the runs of this manual E(S0) lies at most 0.51 E<sub>h</sub> below E<sub>SA</sub>; an E(S0) far below that marks ghost roots ([Ghost states and a collapsed SI spectrum](https://reksstudio.github.io/manual/diagnose/index.md#diag-ghost-states)).

#### SSR eigenvectors and Chirgwin–Coulson weights {#ssr-composition}

Eigenvector c of each state over the configurations of its cassette, and the Chirgwin–Coulson weights ω<sub>j</sub> ([Chirgwin–Coulson weights](https://reksstudio.github.io/manual/concepts/index.md#cc-weights)), printed in `Adiabatic states` ([SSR state energies](#ssr-energies)).

* **On:** SI present

* **Units:** dimensionless (coefficients); % (printed weights)

* **Stored:** `SSR CONFIGURATION COEFFICIENTS (IN CASSETTE <e>)` (states × configurations; `REKS_REPORT_LEVEL` ≥ 3)

- The weights are printed, not stored.
- Sign of a state: its largest coefficient is positive.

#### SI Hamiltonian and overlap {#si-matrices}

Hamiltonian H and overlap S of the cassette over its configurations, before diagonalization; the printed block gives dimensions and the rank after Löwdin regularization.

On: SI present

Units: E<sub>h</sub> (H); dimensionless (S)

$$
V_{ij} = \tilde H_{ij} - \tilde S_{ij}\,\frac{\tilde H_{ii} + \tilde H_{jj}}{2}, \qquad \tilde S_{ij} = \frac{S_{ij}}{\sqrt{S_{ii} S_{jj}}}, \quad \tilde H_{ij} = \frac{H_{ij}}{\sqrt{S_{ii} S_{jj}}}
$$

```log
=> SI Hamiltonian: dimension, matrix elements and eigenproblem, cassette 0 <=

   Configurations        18
   Microstates           37       entering the matrix elements of this cassette
   Matrix elements       171      diagonal 18, off-diagonal 153
   Overlap               S != I
   Eigenproblem          H c = E S c, dimension 18
   Regularization        rank-revealing Lowdin, sigma = 2.00e-10: the 18 configurations
                         span 16 dimensions (2 overlap null modes removed)
   Independent states    16
```

```log
Consistency           max |V| = 2.5706 mEh over pairs with |S_ij|/sqrt(S_ii S_jj) > 0.99 (PPS1 / PPS2)
```

Stored: `SSR CONFIGURATION HAMILTONIAN (IN CASSETTE <e>)`, `SSR CONFIGURATION OVERLAP SPARSE (IN CASSETTE <e>)` (rows \[i n<sub>cfg</sub> + j, S<sub>ij</sub>]), with `SI_REKS_DH` also `SSR CONFIGURATION DRESSING (IN CASSETTE <e>)`; stored at `REKS_REPORT_LEVEL` ≥ 3, up to 8 active orbitals

* Matrices and the number of overlapping pairs are printed at `REKS_REPORT_LEVEL` ≥ 4, matrices up to 8 active orbitals.
* `Independent states` = `Configurations` − overlap null modes − ghost roots. A `Regularization` line appears when null modes are removed, a `Ghost states` line when ghost roots ([Adiabatic (SSR) states](https://reksstudio.github.io/manual/concepts/index.md#ssr-states)) are removed. On the Davidson path the last line reads `Computed states k of r (lowest roots, Davidson)` ([SI Davidson solver](#si-davidson)).
* Two configurations with |S̃<sub>ij</sub>| close to 1 are nearly the same function; their coupling then follows from the overlap, and V<sub>ij</sub> vanishes for two identical functions.
* The `Consistency` line, from `REKS_REPORT_LEVEL` 4 (second fragment, H<sub>4</sub> REKS(4,4)), gives the largest |V<sub>ij</sub>| in mE<sub>h</sub> over the pairs with |S̃<sub>ij</sub>| > 0.99 (a fixed bound, not an option) and the pair where it occurs; without such a pair the line is absent. The code sets no bound on |V<sub>ij</sub>|.

#### Orbitals of the SI step {#si-orbitals}

SA-REKS orbitals in which the SI Hamiltonian, the state properties and the Dyson MO arrays are written (AO × MO), one set for every cassette.

* **On:** SI present

* **Units:** AO coefficients

* **Printed:** no

* **Stored:** `SA-REKS ORBITALS`

### Unrelaxed state and transition properties {#unrelaxed-state-and-transition-properties}

#### Transition dipole moments and length-form oscillator strengths {#transition-dipole}

Transition dipoles between adiabatic states from the unrelaxed transition densities, and the length-form oscillator strengths.

On: `SI_REKS_ANALYSIS` `TRANSITION_DIPOLE` (default: always)

For: pairs I \< J

Units: e a<sub>0</sub> (stored); e a<sub>0</sub> and D (printed); f dimensionless

$$
\Delta E = E_J - E_I, \qquad \lambda = hc/\Delta E
$$

$$
\boldsymbol\mu_{IJ} = \langle I|\hat{\boldsymbol\mu}|J\rangle, \qquad \hat{\boldsymbol\mu} = -\sum_i \mathbf r_i
$$

$$
f_{\mathrm{len}} = \tfrac{2}{3}\,\Delta E\,|\boldsymbol\mu_{IJ}|^2 \quad (\Delta E \text{ in } E_{\mathrm h})
$$

```log
=> Transition dipole moments and oscillator strengths [TRANSITION_DIPOLE], cassette 0 <=

   Transition   dE [eV]  lambda [nm]  mu_x [e a0]  mu_y [e a0]  mu_z [e a0]  |mu| [e a0]   |mu| [D]      f_len
   -------------------------------------------------------------------------------------------------------------
   S0->S1         3.239        382.8     0.000000    -0.000655     0.000000     0.000655   0.001665    0.00000
   S0->S2         3.491        355.1     0.000000     0.000000    -0.048921     0.048921   0.124345    0.00020
   S0->S3         3.534        350.9     0.000000     0.000000    -0.371480     0.371480   0.944207    0.01195 *
[...]
   * = length and velocity forms differ by more than a factor of 3 (tested when f_len or f_vel > 1e-3):
   the hypervirial relation |p| = dE |mu| does not hold for these approximate states; f is qualitative only.
```

Stored: `SSR ELECTRIC TRANSITION DIPOLE MOMENTS (LEN)` (pairs I \< J × 3), `SSR OSCILLATOR STRENGTHS (LEN)` (states × states, symmetric); from root 0: `SSR ROOT 0 -> ROOT <n> ELECTRIC TRANSITION DIPOLE MOMENT (LEN)`, `SSR ROOT 0 -> ROOT <n> OSCILLATOR STRENGTH (LEN)`

* The `*` flag after f<sub>len</sub> (length and velocity forms differ by more than a factor of 3, tested when f<sub>len</sub> or f<sub>vel</sub> exceeds 10<sup>-3</sup>) appears only when the velocity table is computed too (`E_TDM_VEL` or `M_TDM`).
* λ prints `-` for a gap that prints as 0.000 eV.

#### Velocity-form transition moments and oscillator strengths {#transition-velocity}

Velocity-form transition moments and oscillator strengths, printed with the magnetic moments ([Magnetic transition moments and rotatory strengths](#transition-magnetic)).

On: `SI_REKS_ANALYSIS` `E_TDM_VEL` (default: on)

For: pairs I \< J

Units: a.u.; f dimensionless

$$
\mathbf p_{IJ} = \langle I|\nabla|J\rangle, \qquad f_{\mathrm{vel}} = \frac{2}{3\,\Delta E}\,|\mathbf p_{IJ}|^2
$$

```log
=> Velocity-form and magnetic transition moments, rotatory strengths [E_TDM_VEL, M_TDM], cassette 0 <=

   Transition         p_x         p_y         p_z         m_x         m_y         m_z       f_vel         R_vel
   ------------------------------------------------------------------------------------------------------------
   S0->S1        0.000000   -0.000175    0.000000   -0.378467    0.000000    0.000000    0.000000      0.000000
   S0->S2        0.000000    0.000000    0.002049    0.000000    0.000000    0.000000    0.000022      0.000000
   S0->S3        0.000000    0.000000    0.014465    0.000000    0.000000    0.000000    0.001074 *    0.000000
```

Stored: `SSR ELECTRIC TRANSITION DIPOLE MOMENTS (VEL)`, `SSR OSCILLATOR STRENGTHS (VEL)`; from root 0: `SSR ROOT 0 -> ROOT <n> ELECTRIC TRANSITION DIPOLE MOMENT (VEL)`, `SSR ROOT 0 -> ROOT <n> OSCILLATOR STRENGTH (VEL)`

* `*` after f<sub>vel</sub>: same test as after f<sub>len</sub> ([Transition dipole moments and length-form oscillator strengths](#transition-dipole)).
* The NAC sum-rule check against −p ([Nonadiabatic coupling vectors](#nac)) is printed only when these moments exist.

#### Magnetic transition moments and rotatory strengths {#transition-magnetic}

Magnetic transition moments and velocity-form rotatory strengths, printed in the velocity table ([Velocity-form transition moments and oscillator strengths](#transition-velocity)).

On: `SI_REKS_ANALYSIS` `M_TDM` (default: on)

For: pairs I \< J; `M_TDM` also computes the transition dipoles

Units: a.u.

$$
\boldsymbol\mu_{IJ} = -\langle I|\mathbf r|J\rangle, \qquad \mathbf p_{IJ} = \langle I|\nabla|J\rangle, \qquad \mathbf m_{IJ} = -\tfrac12\,\langle I|\mathbf r\times\nabla|J\rangle, \qquad R_{\mathrm{len}} = \boldsymbol\mu_{IJ}\cdot\mathbf m_{IJ}, \qquad R_{\mathrm{vel}} = -\frac{\mathbf p_{IJ}\cdot\mathbf m_{IJ}}{\Delta E}
$$

Stored: `SSR MAGNETIC TRANSITION DIPOLE MOMENTS` (pairs × 3), `SSR ROTATORY STRENGTHS (LEN)`, `SSR ROTATORY STRENGTHS (VEL)` (states × states, antisymmetric); from root 0: `SSR ROOT 0 -> ROOT <n> MAGNETIC TRANSITION DIPOLE MOMENT`, `SSR ROOT 0 -> ROOT <n> ROTATORY STRENGTH (LEN)`, `SSR ROOT 0 -> ROOT <n> ROTATORY STRENGTH (VEL)`

* μ includes the electron charge −1; m is real (the factor i of the operator is dropped).
* R<sub>len</sub> is stored, not printed; the table prints R<sub>vel</sub>.

#### Natural orbitals and occupations of the active space {#natural-orbitals}

Eigenvectors and eigenvalues of the active 1-RDM of each state; orbitals expanded over the active MOs.

On: `SI_REKS_ANALYSIS` `NO_OCCUPATIONS` (default: always)

Units: electrons (occupations)

```log
=> Natural occupation numbers and natural orbitals of the active space [NO_OCCUPATIONS], cassette 0 <=

   S0
     occ         1.933337    1.521446    0.478239    0.066978
     --------------------------------------------------------
     NO 1        1.0000 a    0.0000 b    0.0000 c   -0.0001 d
     NO 2        0.0000 a    1.0000 b    0.0002 c    0.0000 d
     NO 3        0.0000 a   -0.0002 b    1.0000 c    0.0000 d
     NO 4        0.0001 a    0.0000 b    0.0000 c    1.0000 d
[...]
   occ = natural occupation; NO k = natural orbital k, expansion coefficients over the active MOs.
```

Stored: `SSR ROOT <n> NATURAL OCCUPATIONS` (1 × M), `SSR ROOT <n> (IN CASSETTE <e>) ACTIVE NATURAL ORBITALS` (M × M), `SSR ROOT <n> (IN CASSETTE <e>) NATURAL ORBITALS` (AO × M)

Files: `<prefix>.no.<label>_cassette<e>.molden` (`MOLDEN_WRITE`, stored states above 0)

* Stored occupations are in descending order (NO 1 = largest); the printed rows follow the active MOs, each NO on the row of its dominant MO coefficient, and the occ header follows that row order.

#### Radical character {#radical-character}

Indices y<sub>0</sub>, y<sub>1</sub> (occupations of the LUNO and LUNO+1) and the effective numbers of unpaired electrons, over the active natural occupations n<sub>a</sub> of the state (descending).

On: `SI_REKS_ANALYSIS` `RADICAL` (default: off)

Units: y dimensionless; N electrons

$$
y_i = n_{\mathrm{LUNO}+i}, \qquad \mathrm{LUNO} = N_{\mathrm{act}}/2 \ (\text{0-based}), \qquad i = 0, 1
$$

$$
N_D = \sum_a n_a(2-n_a), \qquad N_U = \sum_a \min(n_a,\, 2-n_a), \qquad N_{U,\mathrm{nl}} = \sum_a n_a^2(2-n_a)^2
$$

```log
=> Radical character [RADICAL], cassette 0 <=

   State             y0          y1         N_D         N_U      N_U,nl
   --------------------------------------------------------------------
   S0          0.478239    0.066978    1.714212    1.090434    1.093137
   S1          0.971846    0.080285    2.306662    2.104262    2.044339
[...]
   --------------------------------------------------------------------
   Radical character of each state. y0, y1 = diradical/tetraradical indices
   from the LUNO/LUNO+1 occupations (0 = closed shell, 1 = pure radical).
   N_D, N_U, N_U,nl = effective number of unpaired electrons, sums over the
   active natural orbitals: N_D = sum occ(2-occ) (Takatsuka-Fueno-Yamaguchi),
   N_U = sum min(occ, 2-occ) (Head-Gordon, linear), N_U,nl = sum occ^2 (2-occ)^2
   (Head-Gordon, nonlinear).
```

Stored: `SSR ROOT <n> RADICAL INDICES` (1 × 5: y0, y1, N_D, N_U, N_U,nl), `SSR ROOT <n> UNPAIRED ATOMIC POPULATIONS` (1 × atoms)

* Unpaired atomic populations are stored, not printed.
* y<sub>0</sub>, y<sub>1</sub> equal the corresponding occupations in `Natural occupation numbers and natural orbitals` ([Natural orbitals and occupations of the active space](#natural-orbitals)); they are not Yamaguchi's spin-projected index. `-` is printed when the active space has no LUNO or LUNO+1.
* 2S > 0: the spin-unpaired electrons are counted as well, N<sub>D</sub> ≥ N<sub>U</sub> ≥ 2S; a LUNO opened by the spin gives y ≈ 1.

Ref: N<sub>D</sub>: [Takatsuka et al., Theor. Chim. Acta 1978, 48, 175](https://reksstudio.github.io/manual/reference/index.md#takatsuka1978-odd-electrons); N<sub>U</sub> (linear) and N<sub>U,nl</sub> (nonlinear): [Head-Gordon, Chem. Phys. Lett. 2003, 372, 508](https://reksstudio.github.io/manual/reference/index.md#head-gordon2003-unpaired).

#### Permanent and difference dipole moments (unrelaxed) {#permanent-dipole}

Dipole moment of each state from the unrelaxed state density, origin 0, and the difference dipole relative to S0.

On: `SI_REKS_ANALYSIS` `DIPOLE` (or `MULTIPOLE(n)`) (default: off)

For: difference dipoles: two or more states

Units: e a<sub>0</sub> (stored); e a<sub>0</sub> and D (printed)

$$
\boldsymbol\mu_I = \sum_A Z_A \mathbf R_A - \langle I|\textstyle\sum_i \mathbf r_i|I\rangle
$$

$$
\Delta\boldsymbol\mu_I = \boldsymbol\mu_I - \boldsymbol\mu_{S_0}
$$

```log
=> Dipole moment (unrelaxed state density matrix) [DIPOLE], cassette 0 <=

   State       mu_x [e a0]  mu_y [e a0]  mu_z [e a0]  |mu| [e a0]     |mu| [D]
   ---------------------------------------------------------------------------
   S0             0.000000     0.000000     0.001361     0.001361     0.003460
   S1             0.000000     0.000000     0.014160     0.014160     0.035990
```

Stored: `SSR ROOT <n> DIPOLE` (1 × 3)

* Difference dipoles are printed, not stored.

#### Quadrupole moments of the states (unrelaxed) {#quadrupole}

Full Cartesian quadrupole of each state (nuclei and electrons, origin 0) from the unrelaxed state density, and its traceless part.

On: `SI_REKS_ANALYSIS` `QUADRUPOLE` (or `MULTIPOLE(n)`, n ≥ 2) (default: off)

Units: e a<sub>0</sub><sup>2</sup>

$$
Q_{\mathrm{tl},ij} = Q_{ij} - \tfrac13\,\mathrm{tr}(Q)\,\delta_{ij}
$$

```log
=> Quadrupole moment (unrelaxed state density matrix) [QUADRUPOLE], cassette 0 <=

   State                         xx          xy          xz          yy          yz          zz
   --------------------------------------------------------------------------------------------
   S0        Q_ij         -9.219040    0.000000    0.000000  -12.218037    0.000000   -6.877916
             Q_tl_ij       0.219291    0.000000    0.000000   -2.779706    0.000000    2.560415
```

Stored: `SSR QUADRUPOLES`, `SSR TRACELESS QUADRUPOLES` (states × 6)

* Components xx, xy, xz, yy, yz, zz.

#### Transition second moments {#transition-second-moments}

Cartesian second moments of the transition density of each pair, trace included.

On: `SI_REKS_ANALYSIS` `TRANSITION_QUADRUPOLE` (or `MULTIPOLE(n)`, n ≥ 2) (default: off)

For: pairs I \< J

Units: e a<sub>0</sub><sup>2</sup>

$$
\langle I|\textstyle -\sum r_i r_j|J\rangle, \qquad i, j = x, y, z
$$

```log
=> Transition second moments [TRANSITION_QUADRUPOLE], cassette 0 <=

   Transition          xx          xy          xz          yy          yz          zz
   ----------------------------------------------------------------------------------
   S0->S1        0.000000    0.000000    0.000000    0.000000    0.389350    0.000000
   S0->S2       -0.056698    0.000000    0.000000   -0.138337    0.000000    0.457194
[...]
   Its traceless part governs electric-quadrupole transitions, not contained in f_len.
```

Stored: `SSR TRANSITION QUADRUPOLES` (pairs × 6: xx, xy, xz, yy, yz, zz)

#### Cartesian multipole moments of order l ≥ 3 {#multipoles}

Cartesian multipole moments of order l of each state (nuclei included) and of each transition; components x<sup>a</sup> y<sup>b</sup> z<sup>c</sup>, a + b + c = l, in lexicographic order, origin 0, trace included.

On: `SI_REKS_ANALYSIS` `MULTIPOLE(n)`, n ≥ 3 (default: off)

For: one table per order l = 3..n

Units: e a<sub>0</sub><sup>l</sup>

$$
M_I = \sum_A Z_A\, x_A^a y_A^b z_A^c - \langle I|\textstyle\sum_i x_i^a y_i^b z_i^c|I\rangle
$$

$$
M_{IJ} = \langle I|\textstyle -\sum_i x_i^a y_i^b z_i^c|J\rangle
$$

```log
=> State and transition multipole moments of order 3 (unrelaxed state density matrix) [MULTIPOLE(3)], cassette 0 <=

   State              xxx         xxy         xxz         xyy         xyz         xzz         yyy         yyz         yzz         zzz
   ----------------------------------------------------------------------------------------------------------------------------------
   S0            0.000000    0.000000   -0.012916    0.000000    0.000000    0.000000    0.000000    0.066607    0.000000    0.140139
   S1            0.000000    0.000000    0.110874    0.000000    0.000000    0.000000    0.000000    0.088748    0.000000    0.413697
```

Stored: `SSR OCTUPOLES` (l = 3), `SSR HEXADECAPOLES` (l = 4), `SSR <2^l>-POLES` (l ≥ 5: `SSR 32-POLES`, …); `SSR TRANSITION OCTUPOLES`, `SSR TRANSITION HEXADECAPOLES`, `SSR TRANSITION <2^l>-POLES`

#### Atomic charges of the states (unrelaxed) {#atomic-charges}

Mulliken and Löwdin charges of each state from the spin-summed unrelaxed state density P<sup>(I)</sup> = D<sup>c</sup> + C<sub>a</sub> ρ<sup>(II)</sup> C<sub>a</sub><sup>T</sup> (core D<sup>c</sup> included).

On: `SI_REKS_ANALYSIS` `MULLIKEN_CHARGES` / `LOWDIN_CHARGES` (default: off)

Units: e

$$
q^{\mathrm M}_A = Z_A - \sum_{\mu\in A}(\mathbf P^{(I)}\mathbf S)_{\mu\mu}, \qquad q^{\mathrm L}_A = Z_A - \sum_{\mu\in A}(\mathbf S^{1/2}\mathbf P^{(I)}\mathbf S^{1/2})_{\mu\mu}
$$

```log
=> Atomic charges (unrelaxed state density matrix) [MULLIKEN_CHARGES, LOWDIN_CHARGES], cassette 0 <=

   Mulliken
   Atom                S0          S1          S2          S3          S4
   ----------------------------------------------------------------------
   H1            0.027218    0.039518    0.006777    0.142454   -0.038990
   H2           -0.027218   -0.039518   -0.006777   -0.142454    0.038990
   H3           -0.027218   -0.039518   -0.006777   -0.142454    0.038990
   H4            0.027218    0.039518    0.006777    0.142454   -0.038990
   ----------------------------------------------------------------------

   Mulliken, change X(Sj) - X(Si); - = |change| < 0.1; unchanged rows and tables omitted
   Atom            S0->S1      S0->S2      S0->S3      S0->S4
   ----------------------------------------------------------
   H1                   -           -    0.115237           -
   H2                   -           -   -0.115237           -
   H3                   -           -   -0.115237           -
   H4                   -           -    0.115237           -
   ----------------------------------------------------------
```

Stored: `SSR ROOT <n> MULLIKEN CHARGES`, `SSR ROOT <n> LOWDIN CHARGES` (1 × atoms)

* Change tables X(S<sub>j</sub>) − X(S<sub>i</sub>) print entries with |change| ≥ `SI_REKS_ANALYSIS_CHANGE_MIN` (default 0.1); rows and tables without such a change are omitted.

#### Atomic spin populations of the states (2S > 0) {#atomic-spins}

Mulliken and Löwdin spin populations of each state of a 2S > 0 cassette, from the spin density Q = D<sup>α</sup> − D<sup>β</sup> of its M<sub>S</sub> = S component.

On: `SI_REKS_ANALYSIS` `MULLIKEN_SPINS` / `LOWDIN_SPINS` (default: off)

For: cassettes with 2S > 0

Units: electrons

$$
s^{\mathrm M}_A = \sum_{\mu\in A}(\mathbf Q\mathbf S)_{\mu\mu}, \qquad s^{\mathrm L}_A = \sum_{\mu\in A}(\mathbf S^{1/2}\mathbf Q\mathbf S^{1/2})_{\mu\mu}, \qquad \mathbf Q = \mathbf D^{\alpha} - \mathbf D^{\beta}\ \ (M_S = S)
$$

$$
\sum_A s_A = 2M_S
$$

```log
=> Atomic spin populations (unrelaxed state spin density, M_S = S) [MULLIKEN_SPINS, LOWDIN_SPINS], cassette 1 <=

   Mulliken
   Atom                T1          T2          T3          T4          T5
   ----------------------------------------------------------------------
   C1            0.316435    0.079392    0.613467    0.196862    0.263937
   C2            0.316435    0.079392    0.613467    0.196862    0.263937
   C3            0.208320    0.424777    0.184691    0.266664    0.396561
   C4            0.208320    0.424777    0.184691    0.266664    0.396561
   C5            0.475244    0.495831    0.201842    0.536474    0.339502
   C6            0.475244    0.495831    0.201842    0.536474    0.339502
[...]
   Spin population of each atom: s_A = sum_{mu in A} (Q S)_mumu (Mulliken),
   (S^1/2 Q S^1/2)_mumu (Lowdin); Q = D^alpha - D^beta of the M_S = S component,
   sum_A s_A = 2 M_S; another M_S scales s_A by M_S/S.
```

Stored: `SSR ROOT <n> (IN CASSETTE <e>) MULLIKEN SPINS`, `SSR ROOT <n> (IN CASSETTE <e>) LOWDIN SPINS` (1 × atoms)

* Another M<sub>S</sub> component scales s<sub>A</sub> by M<sub>S</sub>/S.
* Change tables as for the charges ([Atomic charges of the states (unrelaxed)](#atomic-charges)).

#### Transition charges {#transition-charges}

Mulliken and Löwdin atomic charges of the transition density ρ<sup>(IJ)</sup> of each pair I → J: the formulas of [Atomic charges of the states (unrelaxed)](#atomic-charges) with P<sup>(I)</sup> replaced by C<sub>a</sub> ρ<sup>(IJ)</sup> C<sub>a</sub><sup>T</sup>, without Z<sub>A</sub>; the charges of a pair sum to 0.

On: `SI_REKS_ANALYSIS` `TRANSITION_CHARGES` (default: off)

For: pairs I \< J

Units: e

```log
=> Transition charges [TRANSITION_CHARGES], cassette 0 <=

   Mulliken
   Atom            S0->S1      S0->S2      S0->S3      S0->S4      S1->S2      S1->S3      S1->S4      S2->S3      S2->S4      S3->S4
   ----------------------------------------------------------------------------------------------------------------------------------
   H1            0.530561    0.102308    0.430130    0.448127   -0.069823    0.449962   -0.524476   -0.000798   -0.069455    0.037488
   H2           -0.260187   -0.102308   -0.430130   -0.448127    0.246307   -0.160567    0.073151    0.000798    0.069455   -0.037488
   H3            0.260187   -0.102308   -0.430130   -0.448127   -0.246307    0.160567   -0.073151    0.000798    0.069455   -0.037488
   H4           -0.530561    0.102308    0.430130    0.448127    0.069823   -0.449962    0.524476   -0.000798   -0.069455    0.037488
   ----------------------------------------------------------------------------------------------------------------------------------
[...]
   Transition charge of each atom for I -> J (e); measures the localization of the transition density.
```

Stored: `SSR TRANSITION MULLIKEN CHARGES`, `SSR TRANSITION LOWDIN CHARGES` (pairs × atoms); from root 0: `SSR ROOT 0 -> ROOT <n> TRANSITION MULLIKEN CHARGES`, `SSR ROOT 0 -> ROOT <n> TRANSITION LOWDIN CHARGES`

#### Bond indices of the states (unrelaxed) {#bond-indices}

Mayer and Wiberg–Löwdin bond indices of each atom pair A ≠ B from the spin-summed unrelaxed state density P<sup>(I)</sup> ([Atomic charges of the states (unrelaxed)](#atomic-charges)); in a 2S > 0 cassette also from the spin density Q ([Atomic spin populations of the states (2S > 0)](#atomic-spins)).

On: `SI_REKS_ANALYSIS` `MAYER_INDICES` / `WIBERG_LOWDIN_INDICES` (default: off)

For: printed rows: pairs with index ≥ 0.10 in any state; change tables as for the charges ([Atomic charges of the states (unrelaxed)](#atomic-charges))

Units: dimensionless

$$
B^{\mathrm{Mayer}}_{AB} = \sum_{\mu\in A}\sum_{\nu\in B}(\mathbf P\mathbf S)_{\mu\nu}(\mathbf P\mathbf S)_{\nu\mu}, \qquad B^{\mathrm{WL}}_{AB} = \sum_{\mu\in A}\sum_{\nu\in B}\big[(\mathbf S^{1/2}\mathbf P\mathbf S^{1/2})_{\mu\nu}\big]^2
$$

$$
2S > 0:\ \ B^{\mathrm{Mayer}}_{AB} = \sum_{\mu\in A}\sum_{\nu\in B}\big[(\mathbf D\mathbf S)_{\mu\nu}(\mathbf D\mathbf S)_{\nu\mu} + (\mathbf Q\mathbf S)_{\mu\nu}(\mathbf Q\mathbf S)_{\nu\mu}\big], \qquad \mathbf D = \mathbf D^{\alpha} + \mathbf D^{\beta},\ \ \mathbf Q = \mathbf D^{\alpha} - \mathbf D^{\beta}\ \ (M_S = S)
$$

```log
=> Bond indices (unrelaxed state density matrix) [MAYER_INDICES, WIBERG_LOWDIN_INDICES], cassette 0 <=

   Mayer
   Bond                S0          S1          S2          S3          S4
   ----------------------------------------------------------------------
   H1-H2         0.796155    0.194189   -0.013661   -0.011329   -0.051304
   H1-H3        -0.011540   -0.037356    0.048768    0.030875    0.213218
   H1-H4         0.169115    0.126219    0.006133    0.074030   -0.009660
   H2-H3         0.183719    0.441091    0.292452    0.231159   -0.020854
   H2-H4        -0.011540   -0.037356    0.048768    0.030875    0.213218
   H3-H4         0.796155    0.194189   -0.013661   -0.011329   -0.051304
   ----------------------------------------------------------------------
[...]
   Bond order of each atom pair in each state: Mayer and Wiberg-Lowdin indices; pairs with index >= 0.10 in any state.
   Qualitative for correlated states; compare between states, not with integer bond orders.
```

Stored: `SSR ROOT <n> MAYER INDICES`, `SSR ROOT <n> WIBERG LOWDIN INDICES` (atoms × atoms)

* 2S > 0: the Wiberg–Löwdin index takes S<sup>1/2</sup> X S<sup>1/2</sup> in place of X S for X = D, Q (open-shell form). 2S = 0: the spin-summed density only.

Ref: [Mayer, Chem. Phys. Lett. 1983, 97, 270](https://reksstudio.github.io/manual/reference/index.md#mayer1983-bond-order).

#### Natural transition orbitals {#nto}

Hole/particle orbital pairs of the transition density T<sub>pq</sub> with weights w<sub>k</sub>, the participation ratio PR, and the magnitude Ω of the transition density.

On: `SI_REKS_ANALYSIS` `NTO` (default: off)

For: pairs I \< J

Units: dimensionless (weights); AO coefficients (orbitals)

$$
\mathbf T = \boldsymbol\rho^{(IJ)} = \mathbf U\,\mathrm{diag}(s_k)\,\mathbf V^{\mathsf T}, \qquad w_k = \frac{s_k^2}{\sum_l s_l^2}, \qquad \mathrm{PR} = \Big(\sum_k w_k^2\Big)^{-1}
$$

$$
\Omega = \tfrac12 \sum_{pq} T_{pq}^2 = \tfrac12 \sum_k s_k^2
$$

```log
=> Natural transition orbitals (NTO): weights and participation ratios [NTO], cassette 0 <=

   Transition        w_1        w_2        w_3         PR      Omega
   -----------------------------------------------------------------
   S0->S1       0.971162   0.025870   0.002914   1.059509   0.672885
   S0->S2       0.652118   0.344599   0.003155   1.838181   0.394246
   S0->S3       0.744768   0.151028   0.100105   1.702049   0.750894
   S0->S4       0.962585   0.033196   0.003824   1.077951   0.695276
   S0->S5              -          -          -          -   0.028502
[...]
   NTO decomposition of each transition into hole -> electron orbital pairs.
   w_1..w_3 = weights of the leading NTO pairs; PR = participation ratio;
   PR ~ 1 = transition dominated by one NTO pair, larger PR = transition distributed over several pairs.
[...]
   - = Omega < 0.05, NTO decomposition not meaningful.
```

Stored: `SSR NTO WEIGHTS` (pairs × M), `SSR ROOT <I> (IN CASSETTE <e>) -> ROOT <J> (IN CASSETTE <e>) NTO HOLES`, `SSR ROOT <I> (IN CASSETTE <e>) -> ROOT <J> (IN CASSETTE <e>) NTO PARTICLES` (AO × M)

Files: `<prefix>.nto.<label I>-<label J>_cassette<e>.molden` (`REKS_MOLDEN_FOR` `NTO`, stored states above 0); cube `CUBEPROP_TASKS` `SSR_NTOS` (pairs with w ≥ 0.1)

* Holes: columns of U, particles: columns of V (active MOs; AO form C<sub>a</sub>U, C<sub>a</sub>V). T is spin-summed, so a pure singlet single excitation has Ω = 1. The first three weights are printed; weights and PR print `-` when Ω \< 0.05.

Ref: [Martin, J. Chem. Phys. 2003, 118, 4775](https://reksstudio.github.io/manual/reference/index.md#martin2003-nto).

#### Exciton descriptors, hole and electron populations, natural difference orbitals {#exciton}

Descriptors of the transition density (d<sub>h→e</sub>, σ<sub>h</sub>, σ<sub>e</sub>, d<sub>exc</sub>, R<sub>eh</sub>, p<sub>prom</sub>), Löwdin hole and electron populations per atom, and the eigenpairs of the difference density ρ<sup>(JJ)</sup> − ρ<sup>(II)</sup>.

On: `SI_REKS_ANALYSIS` `EXCITON` (default: off)

For: pairs I \< J

Units: distances a<sub>0</sub>; R<sub>eh</sub> dimensionless; populations and p<sub>prom</sub> electrons

$$
\Omega_{AB} = \tfrac12\sum_{\mu\in A}\sum_{\nu\in B}\big[(\mathbf X\mathbf T\mathbf X^{\mathsf T})_{\mu\nu}\big]^2, \quad \mathbf X = \mathbf S^{1/2}\mathbf C_a, \qquad h_A = \sum_B \Omega_{AB}, \quad e_B = \sum_A \Omega_{AB}
$$

$$
\langle \mathbf r\rangle_h = \frac{\mathrm{tr}(\mathbf T^{\mathsf T}\mathbf r\,\mathbf T)}{2\Omega}, \quad \langle \mathbf r\rangle_e = \frac{\mathrm{tr}(\mathbf T\,\mathbf r\,\mathbf T^{\mathsf T})}{2\Omega}, \quad \langle r^2\rangle_h = \frac{\mathrm{tr}(\mathbf T^{\mathsf T}\mathbf r^2\,\mathbf T)}{2\Omega}, \quad \langle \mathbf r_h\cdot\mathbf r_e\rangle = \frac{\sum_a \mathrm{tr}(\mathbf T^{\mathsf T} \mathbf x_a \mathbf T \mathbf x_a)}{2\Omega}
$$

$$
d_{h\to e} = |\langle\mathbf r\rangle_e - \langle\mathbf r\rangle_h|, \qquad \sigma_{h} = \sqrt{\langle r^2\rangle_{h} - |\langle\mathbf r\rangle_{h}|^2}, \qquad \sigma_{e} = \sqrt{\langle r^2\rangle_{e} - |\langle\mathbf r\rangle_{e}|^2}
$$

$$
d_{\mathrm{exc}} = \sqrt{\langle r^2\rangle_h + \langle r^2\rangle_e - 2\langle\mathbf r_h\cdot\mathbf r_e\rangle}, \qquad R_{eh} = \frac{\langle\mathbf r_h\cdot\mathbf r_e\rangle - \langle\mathbf r\rangle_h\cdot\langle\mathbf r\rangle_e}{\sigma_h\sigma_e}
$$

$$
\boldsymbol\rho^{(JJ)} - \boldsymbol\rho^{(II)} = \sum_k \lambda_k \mathbf v_k\mathbf v_k^{\mathsf T}, \qquad p_{\mathrm{prom}} = \sum_{\lambda_k > 0}\lambda_k
$$

```log
=> Exciton descriptors [EXCITON], cassette 0 <=

   Transition    d_h->e   sigma_h   sigma_e     d_exc      R_eh    p_prom
   ----------------------------------------------------------------------
   S0->S1        0.0136    2.9284    3.0406    4.3287   -0.0515    0.9612
   S0->S2        1.3571    2.8903    2.8940    5.2269   -0.5231    1.2418
   S0->S3        0.7069    2.9027    2.9765    4.9056   -0.3634    0.7079
   S0->S4        0.0077    2.7136    3.0074    4.1706   -0.0604    0.9365
   S0->S5             -         -         -         -         -    1.4233
[...]
   ----------------------------------------------------------------------
   Exciton descriptors (a0): d_h->e = hole-electron centroid distance
   (large = stronger charge-transfer character); sigma_h/e = hole/electron sizes;
   d_exc = rms electron-hole separation; R_eh = hole-electron correlation (-1..1);
   p_prom = number of electrons promoted I -> J.
   - = Omega < 0.05, descriptors not meaningful.
```

```log
=> Hole and electron populations [EXCITON], cassette 0 <=

   Hole h_A
   Atom            S0->S1      S0->S2      S0->S3      S0->S4      S1->S2      S1->S3      S1->S4      S2->S3      S2->S4      S3->S4
   ----------------------------------------------------------------------------------------------------------------------------------
   H1            0.360887    0.080108    0.137850    0.256246    0.162984    0.185459    0.240645    0.203023    0.057334    0.091526
   H2            0.136345    0.202971    0.142233    0.102607    0.142353    0.154153    0.054113    0.066620    0.065598    0.037890
   H3            0.136345    0.202971    0.142233    0.102607    0.142353    0.154153    0.054113    0.066620    0.065598    0.037890
   H4            0.360887    0.080108    0.137850    0.256246    0.162984    0.185459    0.240645    0.203023    0.057334    0.091526
   ----------------------------------------------------------------------------------------------------------------------------------
[...]
   Hole (h_A) and electron (e_A) populations of the transition per atom (Lowdin):
   origin and destination of the excited electron; each column sums to Omega of the NTO table.
```

Stored: `SSR EXCITON DESCRIPTORS` (pairs × 7: Ω, d<sub>h→e</sub>, σ<sub>h</sub>, σ<sub>e</sub>, d<sub>exc</sub>, R<sub>eh</sub>, p), `SSR DIFFERENCE DENSITY EIGENVALUES` (pairs × M), `SSR CT OMEGA ATOMS (IN CASSETTE <e>)` (pairs × atoms<sup>2</sup>), `SSR EXCITON HOLE POPULATIONS (IN CASSETTE <e>)`, `SSR EXCITON PARTICLE POPULATIONS (IN CASSETTE <e>)` (pairs × atoms), `SSR ROOT <I> (IN CASSETTE <e>) -> ROOT <J> (IN CASSETTE <e>) NDO` (AO × M)

Files: `<prefix>.ndo.<label I>-<label J>_cassette<e>.molden` (`REKS_MOLDEN_FOR` `NDO`, stored states above 0); cube `CUBEPROP_TASKS` `SSR_NDOS` (|λ| ≥ 0.1), `SSR_ATTACHMENT_DETACHMENT`

* `-` in the d<sub>h→e</sub> … R<sub>eh</sub> columns = Ω below 0.05 (or a zero transition density); p<sub>prom</sub> is printed for every pair.
* x<sub>a</sub>, r and r<sup>2</sup> are the AO dipole and second-moment integrals in the active MO basis; Ω<sub>AB</sub> is the Löwdin form, not the Mulliken-type Ω of [Plasser and Lischka, J. Chem. Theory Comput. 2012, 8, 2777](https://reksstudio.github.io/manual/reference/index.md#plasser2012-charge-transfer). h<sub>A</sub>, e<sub>B</sub> are not normalized; each sums to Ω. NDOs are C<sub>a</sub> v<sub>k</sub>.

Ref: [Plasser et al., J. Chem. Phys. 2014, 141, 024106](https://reksstudio.github.io/manual/reference/index.md#plasser2014-exciton-formalism); [Bäppler et al., Phys. Rev. A 2014, 90, 052521](https://reksstudio.github.io/manual/reference/index.md#bappler2014-exciton).

#### Fragment charge-transfer descriptors {#fragment-ct}

Charge moved between fragments, TheoDORE CT number, participation ratios PR<sub>h</sub>, PR<sub>e</sub>, PR, DEL, localization POS, and Löwdin hole and electron populations per fragment.

On: `SI_REKS_ANALYSIS` `EXCITON` (default: off)

For: a molecule of at least 2 fragments (`--` separators), no ghost fragments or atoms; pairs I \< J

Units: q<sub>moved</sub>, ΔN<sub>F</sub> in e; other columns dimensionless

$$
\tilde\Omega_{FG} = \Omega_{FG}/\Omega, \qquad r_F = \sum_G \tilde\Omega_{FG}, \qquad c_F = \sum_G \tilde\Omega_{GF}, \qquad \mathrm{CT} = \sum_{F\ne G}\tilde\Omega_{FG}
$$

$$
\mathrm{PR}_h = \Big(\sum_F r_F^2\Big)^{-1}, \qquad \mathrm{PR}_e = \Big(\sum_F c_F^2\Big)^{-1}, \qquad \mathrm{PR} = \tfrac12(\mathrm{PR}_h + \mathrm{PR}_e)
$$

$$
\mathrm{DEL} = \Big(\sum_F \big[\tfrac12(r_F + c_F)\big]^2\Big)^{-1}, \qquad \mathrm{POS} = \sum_F F\,\tfrac12(r_F + c_F)
$$

$$
\Delta N_F = N^{\mathrm L}_F(J) - N^{\mathrm L}_F(I), \qquad q_{\mathrm{moved}} = \sum_F \max(0, \Delta N_F)
$$

```log
=> Fragments: charge-transfer descriptors [EXCITON], cassette 0 <=

   Transition   q_moved [e]              CT      PR_h      PR_e        PR       DEL       POS
   ------------------------------------------------------------------------------------------
   S0->S1          0.001243        0.546581  1.999999  1.999991  1.999995  1.999999  1.500368
   S0->S2          0.086744        0.990392  1.827652  1.830430  1.829041  1.999996  1.500679
   S0->S3          0.086507        0.824316  1.950256  1.950865  1.950561  1.999999  1.499749
   S0->S4          0.000886        0.557573  1.999991  1.999999  1.999995  1.999996  1.500741
   S0->S5          0.000653               -         -         -         -         -         -
[...]
   dN_F = Lowdin population of F in (J - I). CT = TheoDORE CT number: fraction of
   the excitation with hole and electron on different fragments (both directions summed).
   PR_h, PR_e, PR, DEL = participation ratios for hole, electron, both, and exciton delocalization.
   POS = fragment where the excitation is localized (1 = F1, 2 = F2, ...).
   F1 = atoms 1-3, F2 = atoms 4-6.
```

```log
=> Fragments: hole and electron populations [EXCITON], cassette 0 <=

   Hole h_F
   Fragment        S0->S1      S0->S2      S0->S3      S0->S4      S1->S2      S1->S3      S1->S4      S2->S3      S2->S4      S3->S4
   ----------------------------------------------------------------------------------------------------------------------------------
   F1            0.497232    0.283079    0.280083    0.358853    0.305337    0.339612    0.294757    0.269643    0.122932    0.129416
   F2            0.497232    0.283079    0.280083    0.358853    0.305337    0.339612    0.294757    0.269643    0.122932    0.129416
   ----------------------------------------------------------------------------------------------------------------------------------
[...]
   h_F, e_F = hole and electron populations of the transition density (Lowdin).
```

Stored: `SSR CT FRAGMENT DESCRIPTORS` (pairs × 6: CT, PR_h, PR_e, PR, DEL, POS), `SSR CT FRAGMENT HOLE POPULATIONS (IN CASSETTE <e>)`, `SSR CT FRAGMENT PARTICLE POPULATIONS (IN CASSETTE <e>)` (pairs × fragments)

* q<sub>moved</sub> and Net ΔN<sub>F</sub> are printed, not stored.
* Ω<sub>FG</sub> sums the atom-pair Ω<sub>AB</sub> of [Exciton descriptors, hole and electron populations, natural difference orbitals](#exciton) over the fragments; F in POS is 1-based; N<sup>L</sup><sub>F</sub> is the Löwdin active population of fragment F. CT to POS print `-` when Ω \< 0.05; q<sub>moved</sub> is always printed.
* The fragment line (`F1 = atoms 1-3, F2 = atoms 4-6`) shows the partition used.

Ref: [Plasser and Lischka, J. Chem. Theory Comput. 2012, 8, 2777](https://reksstudio.github.io/manual/reference/index.md#plasser2012-charge-transfer); [Plasser, J. Chem. Phys. 2020, 152, 084108](https://reksstudio.github.io/manual/reference/index.md#plasser2020-theodore) (TheoDORE).

#### Fragment couplings (FCD, FED, FSD) {#fragment-couplings}

Diabatic coupling V<sub>F</sub> between fragments F and G: FCD from the charge difference D = q(F) − q(G) (Löwdin and Mulliken charges); FED from the excitation difference D = x(F) − x(G) between excited states (2S = 0); FSD from the spin difference D = s(F) − s(G) (Löwdin spin populations) between the states of a 2S > 0 cassette, in place of FED.

On: `SI_REKS_ANALYSIS` `FRAGMENT_COUPLINGS` (default: on)

For: a molecule of at least 2 fragments (`--` separators), no ghost fragments or atoms; FED needs at least 2 excited states; FSD every pair of states of a 2S > 0 cassette; printed: pairs with |D<sub>I</sub> − D<sub>J</sub>| ≥ 0.1

Units: E<sub>h</sub> (stored); E<sub>h</sub> and meV (printed)

$$
V_{mn} = \frac{(E_n - E_m)\,D_{mn}}{\sqrt{(D_{mm} - D_{nn})^2 + 4D_{mn}^2}}
$$

$$
\text{FCD:}\ D_{mn} = q^F_{mn} - q^G_{mn}, \quad q^F_{mm} = \sum_{A\in F} q_A(m), \quad q^F_{mn} = \sum_{A\in F} q_A(m\to n)
$$

$$
\text{FED:}\ D_{mn} = x^F_{mn} - x^G_{mn}, \quad x^F_{mn} = \tfrac12\,\mathrm{tr}\big[\mathbf T_m^{\mathsf T}(\mathbf G^F\mathbf T_n + \mathbf T_n\mathbf G^F)\big], \quad \mathbf T_m = \boldsymbol\rho^{(0m)}, \quad m, n \ge 1
$$

$$
\text{FSD:}\ D_{mn} = s^F_{mn} - s^G_{mn}, \quad s^F_{mm} = \sum_{A\in F} s^{\mathrm L}_A(m), \quad s^F_{mn} = \sum_{A\in F} \langle m|s^{\mathrm L}_A|n\rangle, \quad m, n \ge 0
$$

```log
=> Fragment diabatic couplings F1 - F2 [FRAGMENT_COUPLINGS], cassette 0 <=

   FCD (fragment charge difference), all pairs of states
   Coupling     V_F Lowdin [Eh]    V_F Lowdin [meV]   V_F Mulliken [Eh]  V_F Mulliken [meV]
   -------------------------------------------------------------------------------------------
   S0/S2              -0.013300            -361.913           -0.010138            -275.881
   S0/S3              -0.055058           -1498.199           -0.049510           -1347.228
[...]
   -------------------------------------------------------------------------------------------
   91 of 120 pairs not printed (|D_I - D_J| < 0.1)

   FED (fragment excitation difference): no pair of excited states with |D_I - D_J| >= 0.1,
   D = x(F1) - x(F2) (none printed)

   Diabatic coupling V_F between F1 and F2: FCD = charge-transfer coupling, D = q(F1) - q(F2);
   FED = excitation-transfer coupling, D = x(F1) - x(F2). Larger |V_F| = stronger
   inter-fragment coupling. Printed: pairs with |D_I - D_J| >= 0.1.
```

```log
FSD (fragment spin difference), all pairs of states
Coupling     V_F Lowdin [Eh]    V_F Lowdin [meV]
------------------------------------------------
T1/T2               0.033841             920.861
T1/T3              -0.042301           -1151.079
T1/T4               0.086969            2366.538
T1/T5              -0.006455            -175.648

T2/T3              -0.094402           -2568.813
T2/T4              -0.120260           -3272.430
T2/T5              -0.002421             -65.886

T3/T4               0.037771            1027.799
T3/T5               0.006001             163.291

T4/T5               0.014133             384.570
------------------------------------------------
Diabatic coupling V_F between F1 and F2: FCD = charge-transfer coupling, D = q(F1) - q(F2);
FSD = spin energy-transfer coupling, D = s(F1) - s(F2), s = Lowdin spin population.
Larger |V_F| = stronger inter-fragment coupling. Printed: pairs with |D_I - D_J| >= 0.1.
```

Stored: `SSR FCD LOWDIN COUPLINGS (FRAGMENTS <F> <G>)`, `SSR FCD MULLIKEN COUPLINGS (FRAGMENTS <F> <G>)`, `SSR FED COUPLINGS (FRAGMENTS <F> <G>)`, `SSR FSD COUPLINGS (FRAGMENTS <F> <G>)` (states × states; F, G from 1)

* States m \< n of one cassette, fragments F \< G; q<sub>A</sub> are the state and transition charges ([Atomic charges of the states (unrelaxed)](#atomic-charges), [Transition charges](#transition-charges)), G<sup>F</sup> the Löwdin projector on the atoms of F. V carries the sign of D<sub>mn</sub>, which follows the state phases; compare |V| with literature values. `*` marks a row where the Löwdin and Mulliken FCD values differ in sign or by more than a factor of 2.
* Computes the state and transition charges, and in a 2S > 0 cassette the Löwdin spins, without printing or storing them when those blocks are not listed.
* FSD: V is invariant to the scale of D, so the M<sub>S</sub> of s cancels. FED is not computed in a 2S > 0 cassette.

Ref: FCD: [Voityuk and Rösch, J. Chem. Phys. 2002, 117, 5607](https://reksstudio.github.io/manual/reference/index.md#voityuk2002-fcd); FED: [Hsu et al., J. Phys. Chem. C 2008, 112, 1204](https://reksstudio.github.io/manual/reference/index.md#hsu2008-fed); FSD: [You and Hsu, J. Chem. Phys. 2010, 133, 074105](https://reksstudio.github.io/manual/reference/index.md#you2010-fsd).

#### Active one-particle density matrices {#active-rdm}

Active 1-RDMs of the adiabatic states (bra I) and diabatic 1-RDMs over the configurations.

On: `SI_REKS_ANALYSIS` `DENSITIES`; diabatic: `REKS_REPORT_LEVEL` ≥ 3 (default: on)

For: the m stored states

Units: electrons

Printed: no

$$
\rho^{(IJ)}_{pq} = \langle I|\hat E_{pq}|J\rangle
$$

Stored: `SSR ACTIVE 1-RDMS (IN CASSETTE <e>)` (row I·m + J, column p·M + q; state k = row k·m + k), `SSR CONFIGURATION 1-RDMS SPARSE (IN CASSETTE <e>)`; 2S > 0: `SSR ROOT <n> (IN CASSETTE <e>) ACTIVE SPIN 1-RDM` (M × M), the active spin density of the M<sub>S</sub> = S component

Files: cube files via `psi4.cubeprop(wfn)` with `CUBEPROP_TASKS` `SSR_DENSITIES` (`SSR_D_<label>_cassette<e>.cube`), `SSR_DIFFERENCE_DENSITIES` (`SSR_DD_<label>-<label 0>_cassette<e>.cube`), `SSR_TRANSITION_DENSITIES` (`SSR_TD_<label I>-<label J>_cassette<e>.cube`)

### Spin energetics {#spin-energetics}

#### Spin-state gaps and Heisenberg J {#spin-state-energetics}

Lowest state of each multiplicity over all cassettes, the gap between manifolds whose 2S differ by 2, the coupling J and the SI lowering of each state.

On: SI cassettes on at least 2 spin manifolds

For: manifolds with a physical root (a manifold declared by an empty block has none); J and its variables: manifolds whose 2S differ by 2

Units: E<sub>h</sub> (stored J); printed E<sub>h</sub>, eV and cm<sup>-1</sup>

$$
\mathrm{Gap} = E(\text{high spin}) - E(\text{low spin}), \qquad J = -\frac{\mathrm{Gap}}{2S_{\mathrm{high}}} \quad \text{for} \quad \hat H = -2J\,\hat{\mathbf S}_A\cdot\hat{\mathbf S}_B
$$

$$
\mathrm{Lowering} = \min_i H_{ii} - E
$$

```log
==> Spin-state energetics <==

    Spins  Low-spin state   High-spin state    E(low spin) [Eh]   E(high spin) [Eh]    Gap [eV]        J [Eh]   J [cm^-1]  Lowering(lo) [eV]  Lowering(hi) [eV]
    -----------------------------------------------------------------------------------------------------------------------------------------------------------
    S/T    S0 (cassette 0)  T1 (cassette 1)    -78.300443970464    -78.279831017158       0.561     -0.010306    -2262.01              0.406              0.106
    -----------------------------------------------------------------------------------------------------------------------------------------------------------
    Spins = the two spin multiplicities compared (S, D, T, Qa, Q, Sx, Sp by 2S = 0..6). Low-/high-spin state = lowest state of each multiplicity over all cassettes.
    Gap = E(high spin) - E(low spin). Lowering(lo/hi) = SI lowering of that state, min_i H_ii - E.
    J = -Gap/(2 S_high), for H = -2J S_A.S_B. J is a spin-coupling constant only if
    the two states have the same open-shell orbitals and similar SI lowering.
```

Stored: `SSR HEISENBERG J` (1 × n), `SSR HEISENBERG J SPIN SECTORS` (rows \[2S_lo, 2S_hi])

* With three or more manifolds the block prints the ratio J(T/Q)/J(S/T); ratio 1 = one J for all spin pairs (Landé interval rule).
* J is a spin-coupling constant only if the two states have the same open-shell orbitals and similar SI lowering (`Lowering(lo)`, `Lowering(hi)`).

### Relaxed properties and EKT {#relaxed-properties-and-ekt}

#### Relaxed dipole, quadrupole and atomic charges {#relaxed-properties}

Dipole, quadrupole (full Cartesian tensor and traceless part) and Mulliken and Löwdin charges of the relaxed density P<sup>r</sup> of the CP-REKS (Z-vector) response of a state ([Unrelaxed and relaxed densities](https://reksstudio.github.io/manual/concepts/index.md#densities)).

On: `SI_REKS_PROPERTY_FOR` lists the state (default: off)

For: `energy()` and `gradient()`; one CP-REKS solve shared with the gradient and NAC targets

Units: e a<sub>0</sub> (dipole; printed also D); e a<sub>0</sub><sup>2</sup> (quadrupole); e (charges)

```log
==> Relaxed properties [SI_REKS_PROPERTY_FOR], cassette 0 <==

 => Dipole moment (relaxed density matrix P^r), cassette 0 <=

    State     mu_x [e a0]  mu_y [e a0]  mu_z [e a0]  |mu| [e a0]     |mu| [D]
    -------------------------------------------------------------------------
    S1           0.000000     0.000000    -0.009032     0.009032     0.022956
    S2           0.000000     0.000000    -0.370408     0.370408     0.941482
    -------------------------------------------------------------------------
    Dipole moment of each state with orbital relaxation, mu = -dE/d(field).
```

```log
=> Quadrupole moment (relaxed density matrix P^r), cassette 0 <=

   State                     xx          xy          xz          yy          yz          zz
   ----------------------------------------------------------------------------------------
   S1    Q_ij         -9.043299    0.000000    0.000000  -10.695051    0.000000   -7.602565
         Q_tl_ij       0.070340    0.000000    0.000000   -1.581413    0.000000    1.511073
   S2    Q_ij         -8.797714    0.000000    0.000000  -11.655657    0.000000   -7.612226
         Q_tl_ij       0.557485    0.000000    0.000000   -2.300458    0.000000    1.742973
   ----------------------------------------------------------------------------------------
   Quadrupole moment of each state with orbital relaxation (e a0^2). Q_ij = full Cartesian
   tensor (nuclei + electrons); Q_tl = traceless part, Q_tl_ij = Q_ij - tr(Q)/3 delta_ij.
```

```log
=> Atomic charges (relaxed density matrix P^r), cassette 0 <=

   Mulliken
   Atom                S1          S2
   ----------------------------------
   C1           -0.362198   -0.421503
   H2            0.180277    0.190664
   H3            0.180277    0.190664
   C4           -0.360926   -0.364996
   H5            0.181285    0.202585
   H6            0.181285    0.202585
   ----------------------------------
```

Stored: `SSR ROOT <n> RELAXED DIPOLE`, `SSR ROOT <n> RELAXED QUADRUPOLES`, `SSR ROOT <n> RELAXED MULLIKEN CHARGES`, `SSR ROOT <n> RELAXED LOWDIN CHARGES`, `SSR ROOT <n> (IN CASSETTE <e>) RELAXED DENSITY` (AO × AO); `CURRENT DIPOLE` = relaxed dipole of the followed root when it is listed, otherwise unset

Files: cube `CUBEPROP_TASKS` `SSR_DENSITIES`: `SSR_D_<label>_relaxed_cassette<e>.cube`

* The EKT block prints the count of the negative natural occupations of P<sup>r</sup> ([Unrelaxed and relaxed densities](https://reksstudio.github.io/manual/concepts/index.md#densities), [EKT ionization energies, pole strengths and Dyson orbitals of SI states](#ekt-states)).

#### Bond indices of the relaxed density {#relaxed-bond-indices}

Mayer and Wiberg–Löwdin indices of P<sup>r</sup>.

* **On:** `SI_REKS_PROPERTY_FOR` lists the state (default: off)

* **Units:** dimensionless

* **Printed:** no

* **Stored:** `SSR ROOT <n> RELAXED MAYER INDICES`, `SSR ROOT <n> RELAXED WIBERG LOWDIN INDICES` (atoms × atoms)

#### EKT ionization energies, pole strengths and Dyson orbitals of SI states {#ekt-states}

Extended Koopmans' theorem on the relaxed energy-weighted density W and the relaxed density P<sup>r</sup> of a state: IP, ε, pole strength per spin orbital, Dyson orbitals; ref = lowest state of the first typed SI cassette (S0 for a singlet cassette).

On: `REKS_EKT` true and `SI_REKS_PROPERTY_FOR` lists the state (default: off)

For: natural orbitals of P<sup>r</sup> with occupation above `REKS_EKT_OCC_TOL` (10<sup>-6</sup>)

Units: E<sub>h</sub> (stored); eV (printed IP), E<sub>h</sub> (printed ε)

$$
\mathbf W\mathbf c_k = \varepsilon_k\,\mathbf P\mathbf c_k, \qquad \mathbf c_k^{\mathsf T}\mathbf P\mathbf c_k = 1, \qquad \mathrm{IP}_k = -\varepsilon_k
$$

$$
\mathbf d_k = \mathbf P\mathbf c_k, \qquad \phi^{\mathrm{Dyson}}_k = \mathbf d_k/\sqrt2, \qquad \mathrm{pole}_k = \tfrac12|\mathbf d_k|^2, \qquad \sum_k \mathrm{pole}_k = \tfrac12\sum_{a\,\mathrm{kept}} p_a
$$

$$
E_{\mathrm{cation}} - E_{\mathrm{ref}} = \mathrm{IP} + E_{\mathrm{state}} - E_{\mathrm{ref}}
$$

```log
==> Ionization energies (EKT) and Dyson orbitals [REKS_EKT], cassette 0 <==

    S1
    Peak    IP [eV]  E(cation)-E(S0) [eV]     eps [Eh]  Strength  occ(MO)   Dyson orbital (MO share [%])   Flag
    ------------------------------------------------------------------------------------------------------------------------------
       1      4.800                 8.039    -0.176391   0.67274  1.02815   10A(d)  94.1, 12A 5.5          active + off occ/2
       2      5.415                 8.654    -0.198985   0.48915  0.97185   8A(b)   99.8                   active
       3      9.552                12.791    -0.351039   0.84157  1.91972   7A(a)   99.3                   active + off occ/2
[...]
    ------------------------------------------------------------------------------------------------------------------------------
    10 rows = one per natural orbital of P^r with occupation > 1e-06; sum of strengths = 8.04658 (sum rule: half the sum of these occupations).
    P^r: 9 negative natural occupations, lowest -8.360e-02; strengths may leave 0..1 by as much.
[...]
    Strength = pole strength per spin orbital (0..1), ~ occ(MO)/2 for a Dyson orbital dominated by one MO;
    occ(MO) = unrelaxed occupation of the leading MO; Dyson orbital = MO shares d_p^2/Strength in %.
    Flag: active = ionization from an active MO, IP error of order 1 eV possible;
          off occ/2 = strength differs from occ(MO)/2;
[...]
    Absolute IPs carry a functional-dependent shift; only peak spacings are reliable.
```

Stored: `SSR ROOT <n> EKT IONIZATION ENERGIES`, `SSR ROOT <n> EKT POLE STRENGTHS`, `SSR ROOT <n> EKT NATURAL OCCUPATIONS`, `SSR ROOT <n> (IN CASSETTE <e>) MO DYSON ORBITALS`, `SSR ROOT <n> (IN CASSETTE <e>) DYSON ORBITALS` (AO × poles)

Files: `<prefix>.dyson.<label>_cassette<e>.molden` (`REKS_MOLDEN_FOR` `DYSON`; Ene = −IP, Occup = pole strength)

* W is the symmetrized energy-weighted density of the state's response, P = P<sup>r</sup> in the MO basis. The problem is solved in the natural orbitals of P with occupations p<sub>a</sub> above `REKS_EKT_OCC_TOL`; smaller and negative ones are dropped.
* States of a 2S > 0 cassette: spin-averaged EKT (spin-summed P<sup>r</sup>); strength = α/β average of the pole strengths.
* One table per state at `REKS_REPORT_LEVEL` 2; level 3 adds the dropped eigenvalues and the Dyson MO block.
* Check `sum of strengths` against half the sum of the occupations, the count of negative natural occupations of P<sup>r</sup>, and the `Flag` column; strengths lie outside 0..1 by up to the lowest negative occupation.

Ref: [Filatov et al., J. Chem. Theory Comput. 2020, 16, 4489](https://reksstudio.github.io/manual/reference/index.md#filatov2020-ekt).

#### EKT ionization energies of the SA-REKS ensemble {#ekt-ensemble}

Extended Koopmans' theorem on the generalized Fock matrix W and the fractional-occupation density D of the SA-REKS ensemble, in the block `==> Ionization energies (EKT) and Dyson orbitals [REKS_EKT], SA-REKS ensemble <==`.

* **On:** `REKS_EKT` true and no state listed in `SI_REKS_PROPERTY_FOR` (default: off)

* **For:** `energy()` and `gradient()`

* **Units:** E<sub>h</sub> (stored); eV (printed IP), E<sub>h</sub> (printed ε)

* **Stored:** `SA-REKS EKT IONIZATION ENERGIES`, `SA-REKS EKT POLE STRENGTHS`, `SA-REKS EKT NATURAL OCCUPATIONS`, `SA-REKS MO DYSON ORBITALS (IN SPIN SECTOR <2S>)`, `SA-REKS DYSON ORBITALS (IN SPIN SECTOR <2S>)`, 2S the manifold of the SA pool; the first three without `(IN SPIN SECTOR <2S>)` only when it is the lowest manifold of the run

* **Files:** `<prefix>.dyson.sa.molden`, `<prefix>.dyson.sa_2s<2S>.molden` when the SA pool is not on the lowest manifold (`REKS_MOLDEN_FOR` `DYSON`)

- The equations of [EKT ionization energies, pole strengths and Dyson orbitals of SI states](#ekt-states) with W the symmetrized generalized Fock matrix and P = diag(2f), f = 1 (core), n/2 (active), 0 (virtual).
- The `State analysis` line of `REKS_EKT` then names the SA-REKS ensemble.

### Gradients, NAC, conical intersections {#gradients-nac-conical-intersections}

#### Nuclear gradients of SSR states {#state-gradient}

Gradient of an adiabatic SSR state from the CP-REKS response.

On: `SI_REKS_GRAD` names the root (default: off)

For: `gradient()`; roots of `SI_REKS_NAC` pairs join the targets without being listed

Units: E<sub>h</sub>/a<sub>0</sub>

$$
\mathbf g = \frac{\mathrm dE}{\mathrm d\mathbf R}, \qquad \text{force} = -\mathbf g
$$

```log
==> SI-SA-REKS analytic gradient: targets <==

    #   Target         Cassette
    ---------------------------
    1   gradient S1 *         0
    2   gradient S2           0
    3   NAC S1/S2             0
    ---------------------------
    * = followed state, returned by gradient().
```

```log
==> Gradient of S1, cassette 0 <==

    E = -78.181411799600 Eh

    Gradient dE/dR of S1 (cassette 0) [Eh/a0]
    Atom                  X                  Y                  Z
    -------------------------------------------------------------
    C1       0.000000000000     0.000000000000    -0.044084342974
    H2       0.007401693887     0.000000000000    -0.001232538380
    H3      -0.007401693887     0.000000000000    -0.001232538380
    C4      -0.000000000001     0.000000000000     0.050609934758
    H5       0.013913877071     0.000000000000    -0.002030257512
    H6      -0.013913877070     0.000000000000    -0.002030257512
    -------------------------------------------------------------
    max |g| = 5.061e-02 Eh/a0   rms |g| = 1.669e-02 Eh/a0   |sum over atoms| = 1.3e-14 Eh/a0
```

```log
==> Returned gradient <==

-Total Gradient:
   Atom            X                  Y                   Z
  ------   -----------------  -----------------  -----------------
     1       -0.000000000000     0.000000000000    -0.044084342974
     2        0.007401693887    -0.000000000000    -0.001232538380
     3       -0.007401693887    -0.000000000000    -0.001232538380
[...]
    Returned gradient of S1 (cassette 0).
```

Stored: `SSR ROOT <n> TOTAL GRADIENT` (atoms × 3); `CURRENT ENERGY` (followed root, set in `energy()` too); `CURRENT GRADIENT`, `SCF TOTAL GRADIENT` (followed root)

* The followed state (`*`) and `CURRENT ENERGY`: [`SI_REKS_GRAD`](https://reksstudio.github.io/options/SI_REKS_GRAD.md).
* A root within `REKS_GRAD_DEGEN_TOL` (10<sup>-6</sup> E<sub>h</sub>) of another physical root of its cassette is computed with a warning.
* `E` of a `Gradient of` block equals the state's energy in `Adiabatic states`; `Returned gradient` names the `*` state and repeats its table.
* Converged response: `Remain` reaches 0 in the CP-REKS solver block ([`REKS_CPREKS_CONV`](https://reksstudio.github.io/options/REKS_CPREKS_CONV.md)); each gradient prints `|sum over atoms|` near zero.

#### Nuclear gradient of the SA-REKS ensemble {#sa-gradient}

Gradient of E<sub>SA</sub>, returned by `gradient()` when no SI root is ordered; blocks `SA-REKS analytic gradient: targets`, `Gradient of the SA-REKS ensemble`, `Returned gradient`.

On: `gradient()` with `SI_REKS_GRAD` and `SI_REKS_NAC` not set

Units: E<sub>h</sub>/a<sub>0</sub>

$$
\mathbf g = \frac{\mathrm dE_{\mathrm{SA}}}{\mathrm d\mathbf R}
$$

Stored: `CURRENT GRADIENT`, `SCF TOTAL GRADIENT` (stock psi4 names)

* `CURRENT DIPOLE` is unset.

#### Nonadiabatic coupling vectors {#nac}

Derivative coupling between two adiabatic states of one cassette: a model part from the SI matrices and a residual part, the derivative of the configuration functions (orbital and FON response).

On: `SI_REKS_NAC` lists the pair or `ALL` (default: off)

For: `gradient()`

Units: 1/a<sub>0</sub>

$$
\mathbf d_{IJ} = \langle I|\tfrac{\mathrm d}{\mathrm d\mathbf R} J\rangle = \mathbf d_{\mathrm{model}} + \mathbf d_{\mathrm{residual}}, \qquad \mathbf d_{JI} = -\mathbf d_{IJ}
$$

$$
\mathbf d_{\mathrm{model}} = \frac{\mathbf c_I^{\mathsf T}\big(\mathrm d\mathbf H/\mathrm d\mathbf R - E_J\,\mathrm d\mathbf S/\mathrm d\mathbf R\big)\,\mathbf c_J}{E_J - E_I}
$$

$$
\textstyle\sum_A \mathbf d_{IJ}(A) = -\mathbf p_{IJ}
$$

```log
==> NAC S1/S2, cassette 0 <==

    E(S2) - E(S1) = 0.009261514036 Eh = 0.252 eV

    Nonadiabatic coupling d_12 = <S1|d/dR S2> [1/a0]
    Atom                  X                  Y                  Z
    -------------------------------------------------------------
    C1       0.000000000000    -5.912274358561    -0.000000000009
    H2      -0.000000000001     1.797613165105     0.000000000005
    H3       0.000000000001     1.797613165103     0.000000000004
    C4       0.000000000000     6.877938308657    -0.000000000005
    H5       0.000000000000    -2.277504206816     0.000000000003
    H6      -0.000000000001    -2.277504206814     0.000000000003
    -------------------------------------------------------------
    |d_12| = 9.955e+00 1/a0   |E(S2) - E(S1)| |d_12| = 9.220e-02 Eh/a0
    sum over atoms of d_12       = (-2.913e-15,  5.882e-03, -1.922e-13) 1/a0
    -p from the velocity moments = (-2.515e-15,  5.882e-03, -1.888e-13) 1/a0   consistent (deviation 2.7e-13)
```

Stored: `SSR ROOT <I> -> ROOT <J> NONADIABATIC COUPLING` (atoms × 3); the root gradients `SSR ROOT <I> TOTAL GRADIENT`, `SSR ROOT <J> TOTAL GRADIENT`

* The sum rule is checked against −p from the velocity moments only when `SI_REKS_ANALYSIS` computes them (`E_TDM_VEL` or `M_TDM`); the line ends with `consistent` when the deviation is ≤ 10<sup>-6</sup>, otherwise it reads `deviation …` without `consistent`. Without the moments the legend prints `-p_12 requires SI_REKS_ANALYSIS E_TDM_VEL`.
* The header prints the gap of the pair ([Quasi-degenerate roots](https://reksstudio.github.io/manual/diagnose/index.md#diag-quasi-degenerate)).

#### Conical-intersection topography {#ci-topography}

Topography of the intersection of the pair A, B (lower, upper root) from the pair gradients G and the NAC: g̃, h̃ rotated by φ to mutual orthogonality, tilt s along them, pitch δ<sub>gh</sub>, asymmetry Δ<sub>gh</sub>, relative tilt σ, tilt heading θ<sub>s</sub>, P (below 1 peaked, above 1 sloped), B (below 1 bifurcating, above 1 single path).

On: `SI_REKS_NAC` lists the pair (default: off)

For: every NAC pair (both root gradients are computed); table when E<sub>B</sub> − E<sub>A</sub> ≤ `REKS_CI_TOPOGRAPHY_GAP` (default 5·10<sup>-3</sup> E<sub>h</sub>), one line otherwise; variables at any gap

Units: E<sub>h</sub>/a<sub>0</sub> (|g̃|, |h̃|, s<sub>x</sub>, s<sub>y</sub>, δ<sub>gh</sub>); rad (φ, θ<sub>s</sub>); dimensionless (Δ<sub>gh</sub>, σ, P, B); E<sub>h</sub> (E<sub>B</sub> − E<sub>A</sub>)

$$
\mathbf g = \tfrac12(\mathbf G_B - \mathbf G_A), \qquad \mathbf h = (E_B - E_A)\,\mathbf d_{AB}, \qquad \mathbf s = \tfrac12(\mathbf G_A + \mathbf G_B)
$$

$$
\phi = \tfrac12\,\mathrm{atan2}(2\,\mathbf g\cdot\mathbf h,\ \mathbf g\cdot\mathbf g - \mathbf h\cdot\mathbf h), \qquad \tilde{\mathbf g} = \cos\phi\,\mathbf g + \sin\phi\,\mathbf h, \qquad \tilde{\mathbf h} = -\sin\phi\,\mathbf g + \cos\phi\,\mathbf h
$$

$$
s_x = \frac{\mathbf s\cdot\tilde{\mathbf g}}{|\tilde{\mathbf g}|}, \qquad s_y = \frac{\mathbf s\cdot\tilde{\mathbf h}}{|\tilde{\mathbf h}|}
$$

$$
\delta_{gh} = \sqrt{\tfrac12\big(|\tilde{\mathbf g}|^2 + |\tilde{\mathbf h}|^2\big)}, \qquad \Delta_{gh} = \frac{|\tilde{\mathbf g}|^2 - |\tilde{\mathbf h}|^2}{|\tilde{\mathbf g}|^2 + |\tilde{\mathbf h}|^2}
$$

$$
\sigma = \frac{\sqrt{s_x^2 + s_y^2}}{\delta_{gh}}, \qquad \theta_s = \mathrm{atan2}(|s_y|, |s_x|)
$$

$$
P = \frac{\sigma^2}{1 - \Delta_{gh}^2}\big(1 - \Delta_{gh}\cos 2\theta_s\big)
$$

$$
B =\Big(\frac{\sigma}{2\Delta_{gh}}\Big)^{2/3}\Big[\big((1+\Delta_{gh})\cos^2\theta_s\big)^{1/3} + \big((1-\Delta_{gh})\sin^2\theta_s\big)^{1/3}\Big]
$$

```log
==> Conical-intersection (CI) topography S1/S2 (cassette 0), E(S2) - E(S1) = 4.092e-03 Eh <==

    Quantity                 Unit             Value
    ----------------------------------------------------------------------
    |g~|                     Eh/a0     4.493416e-02
    |h~|                     Eh/a0     2.373678e-03
[...]
    P                                  9.808603e+01    sloped (P > 1)
    B                                  9.158325e-02    bifurcating (B < 1)
    ----------------------------------------------------------------------
[...]
    P < 1 peaked, > 1 sloped;  B < 1 bifurcating, > 1 single path.
```

```log
CI topography T1/T2: not printed, E(T2) - E(T1) = 1.493 eV > 0.136 eV (5 mEh, REKS_CI_TOPOGRAPHY_GAP).
```

Stored: `SSR ROOT <I> -> ROOT <J> CONICAL INTERSECTION TOPOGRAPHY` (1 × 12: |g̃|, |h̃|, φ, s<sub>x</sub>, s<sub>y</sub>, δ<sub>gh</sub>, Δ<sub>gh</sub>, σ, θ<sub>s</sub>, P, B, E<sub>B</sub> − E<sub>A</sub>), `SSR ROOT <I> -> ROOT <J> BRANCHING PLANE G` (g̃), `SSR ROOT <I> -> ROOT <J> BRANCHING PLANE H` (h̃) (atoms × 3)

* A is the lower root; d<sub>AB</sub> is the full NAC (model + residual). The branch of φ gives |g̃| ≥ |h̃|, so Δ<sub>gh</sub> ∈ \[0, 1] and θ<sub>s</sub> ∈ \[0, π/2]. P is infinite when |h̃| vanishes, B when Δ<sub>gh</sub> vanishes.

Ref: [Fdez. Galván et al., J. Chem. Theory Comput. 2016, 12, 3636](https://reksstudio.github.io/manual/reference/index.md#galvan2016-sa-casscf-nac) and [Fdez. Galván et al., Phys. Chem. Chem. Phys. 2022, 24, 1638](https://reksstudio.github.io/manual/reference/index.md#galvan2022-ci-topography).
