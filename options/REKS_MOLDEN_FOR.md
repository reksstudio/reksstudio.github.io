# `REKS_MOLDEN_FOR`

HTML: <https://reksstudio.github.io/manual/properties/#reks_molden_for>

Chapter: [14. Reading the Output](https://reksstudio.github.io/manual/properties/index.md#reading-output)

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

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

* Families `NO`, `NTO`, `NDO`, `DYSON` as in [Files](https://reksstudio.github.io/manual/properties/index.md#files); `ALL`: every one; `[]`: none.
* Number of files: `NO` one per stored state, `NTO` and `NDO` one per pair of stored states of a cassette (16 states: 120 pairs), limited by [`SI_REKS_STORE_STATES`](https://reksstudio.github.io/options/SI_REKS_STORE_STATES.md); `DYSON` one per state with EKT, e.g. `<prefix>.dyson.S1_cassette0.molden`.
* A family is written when its data are computed: `NO` needs `NO_OCCUPATIONS`, `NTO` the block `NTO`, `NDO` the block `EXCITON` of `SI_REKS_ANALYSIS`, `DYSON` needs `REKS_EKT`; `NO`, `NTO`, `NDO` also a stored state ([`SI_REKS_STORE_STATES`](https://reksstudio.github.io/options/SI_REKS_STORE_STATES.md)). The option computes nothing itself; a family without data is named in the summary: `REKS_MOLDEN_FOR NTO: not written; requires …`.
* Given in the input without `MOLDEN_WRITE`, it switches `MOLDEN_WRITE` on; `MOLDEN_WRITE` false in the input writes no file.

Blocks added at each level; each level prints everything of the levels below. Output lines: one `gradient()` run of H₄ REKS(4,4) with two cassettes, NAC, relaxed properties, EKT and Molden files.

| Level | Adds | Lines |
| - | - | - |
| 1 | `Pre-Iterations`, `Iterations`, `Post-Iterations` (final energy), `Energetics`; the summary of files (`MOLDEN_WRITE`); `CP-REKS: SCF convergence error …`; `Returned gradient` | 334 |
| 2 (default) | Every other block of [Print order](https://reksstudio.github.io/manual/properties/index.md#print-order) (the CP-REKS solver at Psi4 `PRINT` ≥ 1); `REKS Geminal Delocalization` ([`REKS_GEMINAL_DELOC`](https://reksstudio.github.io/options/REKS_GEMINAL_DELOC.md)); orbital energies with the FONs in `Post-Iterations` | 1008 |
| 3 | `XC evaluation … per string … per key` in the setup; `FONs per family`; Hamiltonian counters (`coupled`/`zero`, `Terms`, `Reuse`) and the `Off-diagonal channel` table; under `Adiabatic states` the overlap S_ij / sqrt(S_ii S_jj) of configuration pairs listed in one row; EKT `dropped eigenvalues` and the Dyson MO matrix; `[REKS-GRAD]` `C_eff` per microstate and Psi4 per-channel gradient terms; `==> References <==` | 1352 |
| 4–5 | 4: `REKS Memory Footprint`, `Run diagnostics`, per-iteration solver traces (`[GVB-FON]`, `[ORB-DIIS]`, `[TRAH]`, `[LEVEL_SHIFT]`, …), `CP-REKS Z-Vector Profile`; the SI matrices and the `Consistency` line ([SI Hamiltonian and overlap](https://reksstudio.github.io/manual/properties/index.md#si-matrices)), `Microstate energies (sorted by energy)`, `Fractional Occupation Numbers (active orbitals)`, `Lagrangian eps_pq and ERI (pq\|st)`; the Davidson trace ([SI Davidson solver](https://reksstudio.github.io/manual/properties/index.md#si-davidson)). 5: matrices and microstate energies of every SCF iteration | 2645; 5303 |

Level 3 also stores the arrays over the configurations: coefficients ([SSR eigenvectors and Chirgwin–Coulson weights](https://reksstudio.github.io/manual/properties/index.md#ssr-composition)), Hamiltonian and overlap ([SI Hamiltonian and overlap](https://reksstudio.github.io/manual/properties/index.md#si-matrices)), 1-RDMs ([Active one-particle density matrices](https://reksstudio.github.io/manual/properties/index.md#active-rdm)). Levels 4–5 grow with the active space and the cassette dimension.
