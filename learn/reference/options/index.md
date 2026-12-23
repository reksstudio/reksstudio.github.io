# Option table — REKS Studio Learn

HTML: <https://reksstudio.github.io/learn/reference/options/>

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

[Learn](https://reksstudio.github.io/learn/index.md) › Option table

# Option table

## Option table {#option-table}

[`GUESS_ACTIVE_WINDOW`](#row-guess_active_window) is a general SCF option; the others are REKS options. Seven options have an `REKS_`-prefixed alias, given under the option name; setting both names is an error.

### Active space {#active-space}

| Option | Default | Meaning | Used in |
| - | - | - | - |
| [`REKS`](https://reksstudio.github.io/learn/reference/index.md#reks) `[N, M]` | — (required) | Active space `[N, M]`: N active electrons in M active orbitals; selects the catalog. | One electron pair: H₂, REKS(2,2) Twisted ethylene, REKS(2,2) Twisted ethylene without a seed Two pairs: butadiene, REKS(4,4) Singlets, triplets and the quintet of butadiene S1 gradient and S0/S1 coupling of twisted ethylene Procedure Start REKS Spin manifolds and J Singlets and triplets of linear H₄ · Singlets, triplets and the quintet of linear H₄ · Spin ladder of hexatriene, 2S = 0 to 6 · A triplet configuration in the SA ensemble State properties Dipoles, charges, NTOs, relaxed properties and EKT · Gradient and relaxed properties of a triplet Geometry optimization S0 minimum of ethylene with DL-FIND · T1 minimum of hexatriene Surface hopping Surface hopping of ethylene on S1 · Surface hopping of hexatriene on T1 Conical intersections S0/S1 MECI of ethylene with DL-FIND Solvers and control Four SI cassettes from one SCF · Scan with restarts: linear H₄ · Small basis first: 6-31G(d) to cc-pVTZ · Second-order orbital solver (TRAH): linear H₄ Concepts Active space, core, virtual Input Minimal input · Explicit SA pool and SI cassettes · Required and rejected settings Spin manifolds (2S) and multi-manifold runs Input patterns Properties, gradients, couplings `SI_REKS_GRAD` Guesses and restarts `GUESS_ACTIVE_WINDOW` |

### SA pool {#sa-pool}

| Option | Default | Meaning | Used in |
| - | - | - | - |
| [`SA_REKS_CONFIGS`](https://reksstudio.github.io/learn/reference/index.md#sa_reks_configs) array · alias [`REKS_SA_CONFIGS`](#row-sa_reks_configs) | PPS + OSS pool of scheme 0 on the lowest manifold, 2S = 0 | SA-REKS configuration pool: one block (flat list) or one block per spin manifold (nested list) of names, indices or bulk tokens. | Spin manifolds and J A triplet configuration in the SA ensemble State properties Gradient and relaxed properties of a triplet Solvers and control Four SI cassettes from one SCF Input Minimal input · Explicit SA pool and SI cassettes Spin manifolds (2S) and multi-manifold runs `SA_REKS_2SPIN` |
| [`SA_REKS_WEIGHTS`](https://reksstudio.github.io/learn/reference/index.md#sa_reks_weights) array · alias [`REKS_SA_WEIGHTS`](#row-sa_reks_weights) | uniform `1/n` | Weights of the SA pool entries, configurations first, then the [`sa_reks_extra`](#row-sa_reks_extra) determinants; non-negative, summing to 1. | State properties Gradient and relaxed properties of a triplet Solvers and control Four SI cassettes from one SCF Concepts SA-REKS ensemble and weights Input Minimal input · Explicit SA pool and SI cassettes SA pool and SI cassettes `SA_REKS_CONFIGS` · `SA_REKS_EXTRA` Properties SCF |
| [`SA_REKS_EXTRA`](https://reksstudio.github.io/learn/reference/index.md#sa_reks_extra) array of arrays · alias [`REKS_SA_EXTRA`](#row-sa_reks_extra) | none | Extra Slater determinants of the SA ensemble, as occupation vectors; each has its own weight, carries no FON and enters no SI cassette. | Two pairs: butadiene, REKS(4,4) Window, measured Singlets, triplets and the quintet of butadiene Procedure Start REKS · Check the solution Spin manifolds and J Singlets and triplets of linear H₄ · Singlets, triplets and the quintet of linear H₄ · Spin ladder of hexatriene, 2S = 0 to 6 · A triplet configuration in the SA ensemble Geometry optimization T1 minimum of hexatriene Surface hopping Surface hopping of hexatriene on T1 Solvers and control Second-order orbital solver (TRAH): linear H₄ Concepts SA-REKS ensemble and weights SA pool and SI cassettes `SA_REKS_CONFIGS` · `SA_REKS_WEIGHTS` Spin manifolds (2S) and multi-manifold runs Input patterns Properties SCF |

### SI cassettes {#si-cassettes}

| Option | Default | Meaning | Used in |
| - | - | - | - |
| [`SI_REKS_CONFIGS`](https://reksstudio.github.io/learn/reference/index.md#si_reks_configs) array · alias [`REKS_SI_CONFIGS`](#row-si_reks_configs) | one full-block cassette, lowest manifold | SI-SA-REKS cassettes: the configuration sets whose secular equations give the states, in groups per spin manifold. | Singlets, triplets and the quintet of butadiene Spin manifolds and J Singlets and triplets of linear H₄ · Singlets, triplets and the quintet of linear H₄ · Spin ladder of hexatriene, 2S = 0 to 6 · A triplet configuration in the SA ensemble State properties Gradient and relaxed properties of a triplet Solvers and control Four SI cassettes from one SCF · Second-order orbital solver (TRAH): linear H₄ Concepts SI cassette Input Minimal input · Explicit SA pool and SI cassettes Spin manifolds (2S) and multi-manifold runs `SI_REKS_2SPIN` · Input patterns · Cassette order Properties, gradients, couplings `REKS_GRAD_FD_FALLBACK` Properties Rules for all entries |
| [`SI_REKS_REPORT_STATES`](https://reksstudio.github.io/learn/reference/index.md#si_reks_report_states) int | `5` | States per cassette whose per-state and pair tables are printed; 0 = none, -1 = all. | Concepts SI eigensolver Diagnose Ghost states and a collapsed SI spectrum SA pool and SI cassettes `SI_REKS_SOLVER` Properties Rules for all entries · SSR states |
| [`SI_REKS_STORE_STATES`](https://reksstudio.github.io/learn/reference/index.md#si_reks_store_states) array of int · alias [`REKS_SI_STORE_STATES`](#row-si_reks_store_states) | all; the first 10 if `M ≥ 6` and > 10 configurations | States per cassette whose properties are stored on the wavefunction (arrays, Molden and cube files); 0 = none, -1 = all. | Concepts SI eigensolver Diagnose Ghost states and a collapsed SI spectrum SA pool and SI cassettes `SI_REKS_CONFIGS` · `SI_REKS_REPORT_STATES` · `SI_REKS_SOLVER` · `SI_REKS_DH_ROOTS` Spin manifolds (2S) and multi-manifold runs `SI_REKS_2SPIN` · Cassette order Reading the output `REKS_MOLDEN_FOR` · Files Properties Rules for all entries · SSR states |
| [`SI_REKS_OVERLAP_CUTOFF`](https://reksstudio.github.io/learn/reference/index.md#si_reks_overlap_cutoff) double | `1e-10` | Overlap eigenvalues <code>s ≤ cutoff · s<sub>max</sub></code> of the SI basis are treated as null space and dropped. | Concepts SI Hamiltonian and overlap Diagnose Ghost states and a collapsed SI spectrum |
| [`SI_REKS_SOLVER`](https://reksstudio.github.io/learn/reference/index.md#si_reks_solver) `AUTO`\|`DIRECT`\|`DAVIDSON` | `AUTO` | Eigensolver of each SI cassette: LAPACK on every root, or Davidson on the lowest roots. | Concepts SI eigensolver Properties SSR states |
| [`SI_REKS_DAVIDSON_R_CONVERGENCE`](https://reksstudio.github.io/learn/reference/index.md#si_reks_davidson_r_convergence) double | `1e-12` | Residual norm in E_h each Davidson root of the SI problem converges to. | |
| [`SI_REKS_DH`](https://reksstudio.github.io/learn/reference/index.md#si_reks_dh) bool | `false` | Adds to the SI Hamiltonian the second-order effect of one-electron transfers between geminals. | SA pool and SI cassettes `SI_REKS_DH_SOURCE` Properties, gradients, couplings `SI_REKS_ENV_STATE` Properties SSR states |
| [`SI_REKS_DH_SOURCE`](https://reksstudio.github.io/learn/reference/index.md#si_reks_dh_source) array of str | `SCALAR` for every cassette | Zero-order energy of the [`si_reks_dh`](#row-si_reks_dh) correction, one name per cassette: E_PPS, or the SI roots of a window (`SPECTRAL`). | |
| [`SI_REKS_DH_ROOTS`](https://reksstudio.github.io/learn/reference/index.md#si_reks_dh_roots) array of int | — | Number k of lowest SI roots that a `SPECTRAL` cassette corrects. | SA pool and SI cassettes `SI_REKS_DH_SOURCE` Properties, gradients, couplings `REKS_GRAD_DEGEN_TOL` |

### Spin manifolds {#spin-manifolds}

| Option | Default | Meaning | Used in |
| - | - | - | - |
| [`SA_REKS_2SPIN`](https://reksstudio.github.io/learn/reference/index.md#sa_reks_2spin) array · alias [`REKS_SA_2SPIN`](#row-sa_reks_2spin) | ladder, lowest manifold | Spin manifold 2S of each SA block, one integer per block. | Spin manifolds and J A triplet configuration in the SA ensemble Active space and catalog `REKS` SA pool and SI cassettes `SA_REKS_CONFIGS` · `SA_REKS_WEIGHTS` Spin manifolds (2S) and multi-manifold runs |
| [`SI_REKS_2SPIN`](https://reksstudio.github.io/learn/reference/index.md#si_reks_2spin) array · alias [`REKS_SI_2SPIN`](#row-si_reks_2spin) | ladder, lowest manifold | 2S of each SI group; more than one entry requires the 3-level [`si_reks_configs`](#row-si_reks_configs) form. | Singlets, triplets and the quintet of butadiene Spin manifolds and J Singlets and triplets of linear H₄ · Spin ladder of hexatriene, 2S = 0 to 6 · A triplet configuration in the SA ensemble Geometry optimization T1 minimum of hexatriene Surface hopping Surface hopping of hexatriene on T1 Active space and catalog `REKS` SA pool and SI cassettes `SI_REKS_CONFIGS` · `SI_REKS_STORE_STATES` Spin manifolds (2S) and multi-manifold runs `SA_REKS_2SPIN` · Input patterns · Cassette order Properties, gradients, couplings `SI_REKS_PROPERTY_FOR` · `SI_REKS_GRAD` · `SI_REKS_NAC` Properties SSR states |

### State properties {#state-properties}

| Option | Default | Meaning | Used in |
| - | - | - | - |
| [`SI_REKS_ANALYSIS`](https://reksstudio.github.io/learn/reference/index.md#si_reks_analysis) array | `TRANSITION_DIPOLE`, `NO_OCCUPATIONS`, `E_TDM_VEL`, `M_TDM`, `DENSITIES`, `FRAGMENT_COUPLINGS` | State-property blocks of the SI states to compute, print and store (moments, charges, bond indices, NTO, exciton, …). | Twisted ethylene without a seed Procedure Check the solution Spin manifolds and J Spin ladder of hexatriene, 2S = 0 to 6 · A triplet configuration in the SA ensemble State properties Dipoles, charges, NTOs, relaxed properties and EKT Environment, engines and files Fragment couplings Concepts Unrelaxed and relaxed densities Properties, gradients, couplings State properties Reading the output `REKS_MOLDEN_FOR` · Files Properties Rules for all entries · Unrelaxed state and transition properties · Gradients, NAC, conical intersections |
| [`SI_REKS_ANALYSIS_CHANGE_MIN`](https://reksstudio.github.io/learn/reference/index.md#si_reks_analysis_change_min) double | `0.1` | Smallest state-to-state change of a charge or bond index that is printed. | Properties Unrelaxed state and transition properties |
| [`SI_REKS_PROPERTY_FOR`](https://reksstudio.github.io/learn/reference/index.md#si_reks_property_for) array of arrays | `[]` | States, per cassette, whose dipole, quadrupole, charges and bond indices are evaluated with the relaxed (CP-REKS) density. | State properties Dipoles, charges, NTOs, relaxed properties and EKT · Gradient and relaxed properties of a triplet Concepts SI eigensolver · Unrelaxed and relaxed densities SA pool and SI cassettes `SI_REKS_STORE_STATES` · `SI_REKS_SOLVER` Spin manifolds (2S) and multi-manifold runs `SI_REKS_2SPIN` · Cassette order Properties, gradients, couplings State properties · `SI_REKS_ANALYSIS` · `REKS_EKT` · `SI_REKS_GRAD` · `REKS_CPREKS_CONV` · `SI_REKS_ENV_STATE` Properties Rules for all entries · Relaxed properties and EKT |
| [`REKS_EKT`](https://reksstudio.github.io/learn/reference/index.md#reks_ekt) bool | `false` | Enables EKT: ionization energies, pole strengths and Dyson orbitals of the [`si_reks_property_for`](#row-si_reks_property_for) states or of the SA ensemble. | State properties Dipoles, charges, NTOs, relaxed properties and EKT Concepts Orbitals, orbital energies, SCF convergence Properties, gradients, couplings State properties · `SI_REKS_ANALYSIS` Reading the output `REKS_MOLDEN_FOR` Properties Rules for all entries · Relaxed properties and EKT |
| [`REKS_EKT_OCC_TOL`](https://reksstudio.github.io/learn/reference/index.md#reks_ekt_occ_tol) double | `1e-6` | Cutoff on the density eigenvalues: those at or below it are dropped from the EKT metric. | Properties Relaxed properties and EKT |

### Gradients and couplings {#gradients-and-couplings}

| Option | Default | Meaning | Used in |
| - | - | - | - |
| [`SI_REKS_GRAD`](https://reksstudio.github.io/learn/reference/index.md#si_reks_grad) array of arrays | `[]` (SA ensemble) | Roots whose analytic gradients are computed, per cassette; the first listed root is followed (`CURRENT ENERGY`, returned gradient). | S1 gradient and S0/S1 coupling of twisted ethylene State properties Dipoles, charges, NTOs, relaxed properties and EKT · Gradient and relaxed properties of a triplet Geometry optimization S0 minimum of ethylene with DL-FIND · T1 minimum of hexatriene Surface hopping Conical intersections S0/S1 MECI of ethylene with DL-FIND Concepts SI eigensolver Diagnose Quasi-degenerate roots Input Explicit SA pool and SI cassettes · Worked inputs SA pool and SI cassettes `SI_REKS_STORE_STATES` · `SI_REKS_SOLVER` Spin manifolds (2S) and multi-manifold runs `SI_REKS_2SPIN` · Cassette order Properties, gradients, couplings `SI_REKS_NAC` · `REKS_CPREKS_CONV` Properties SCF · Gradients, NAC, conical intersections |
| [`SI_REKS_NAC`](https://reksstudio.github.io/learn/reference/index.md#si_reks_nac) array | `[]` | Root pairs `[I, J]` per cassette whose nonadiabatic couplings and conical-intersection topography are computed. | S1 gradient and S0/S1 coupling of twisted ethylene State properties Dipoles, charges, NTOs, relaxed properties and EKT Surface hopping Concepts SI eigensolver Input Explicit SA pool and SI cassettes SA pool and SI cassettes `SI_REKS_STORE_STATES` Spin manifolds (2S) and multi-manifold runs `SI_REKS_2SPIN` · Cassette order Properties, gradients, couplings `SI_REKS_GRAD` · `REKS_CPREKS_CONV` Properties Gradients, NAC, conical intersections |
| [`REKS_CPREKS_CONV`](https://reksstudio.github.io/learn/reference/index.md#reks_cpreks_conv) double | `1e-9` | Residual threshold of the CP-REKS (Z-vector) solver. [`reks_cpreks_maxiter`](#row-reks_cpreks_maxiter) (200) bounds its rounds. | S1 gradient and S0/S1 coupling of twisted ethylene Surface hopping Surface hopping of hexatriene on T1 Properties Gradients, NAC, conical intersections |
| [`REKS_CPREKS_MAXITER`](https://reksstudio.github.io/learn/reference/index.md#reks_cpreks_maxiter) int | `200` | Maximum number of rounds of the CP-REKS (Z-vector) solver; exceeding it stops the run with the residual reached. | Properties, gradients, couplings `REKS_CPREKS_CONV` |
| [`REKS_GRAD_DEGEN_TOL`](https://reksstudio.github.io/learn/reference/index.md#reks_grad_degen_tol) double | `1e-6` | Gap below which a requested root is flagged as quasi-degenerate. | Concepts SI eigensolver SA pool and SI cassettes `SI_REKS_DH_ROOTS` Properties Gradients, NAC, conical intersections |
| [`REKS_CI_TOPOGRAPHY_GAP`](https://reksstudio.github.io/learn/reference/index.md#reks_ci_topography_gap) double | `5e-3` | Largest gap at which the topography table of a NAC pair is printed. | Conical intersections Topography of a conical intersection Diagnose Quasi-degenerate roots Properties Gradients, NAC, conical intersections |
| [`REKS_GRAD_FD_FALLBACK`](https://reksstudio.github.io/learn/reference/index.md#reks_grad_fd_fallback) bool | `false` | Permits finite differences of energies in `gradient()` when the analytic gradient is not available. | Input Required and rejected settings Properties, gradients, couplings Environment terms |
| [`REKS_HESS_FD`](https://reksstudio.github.io/learn/reference/index.md#reks_hess_fd) bool | `false` | Permits `hessian()` and `frequency()` by finite differences. | I want to… Input Required and rejected settings |

### Environment {#environment}

| Option | Default | Meaning | Used in |
| - | - | - | - |
| [`SI_REKS_ENV_STATE`](https://reksstudio.github.io/learn/reference/index.md#si_reks_env_state) array of arrays | `[]` (SA density) | SI state whose density, in place of the SA density, polarizes the environment. | I want to… SA pool and SI cassettes `SI_REKS_DH` Properties, gradients, couplings Environment terms |

### Guess {#guess}

| Option | Default | Meaning | Used in |
| - | - | - | - |
| [`GUESS_ACTIVE_WINDOW`](https://reksstudio.github.io/learn/reference/run-control/index.md#guess_active_window) array | `[]` (off) | MOs of the read guess placed in the active columns, one token per active orbital: 0-based index, `HOMO-k` or `LUMO+k`. | Two pairs: butadiene, REKS(4,4) Singlets, triplets and the quintet of butadiene Procedure Choose the pairs · Start REKS Spin manifolds and J Spin ladder of hexatriene, 2S = 0 to 6 · A triplet configuration in the SA ensemble Geometry optimization T1 minimum of hexatriene Diagnose SCF converges instantly to a wrong energy after a restart Guesses and restarts Restart mechanism |

### FONs {#fons}

| Option | Default | Meaning | Used in |
| - | - | - | - |
| [`REKS_FON_INTERP_DELTA`](https://reksstudio.github.io/learn/reference/run-control/index.md#reks_fon_interp_delta) double | `0.4` | Parameter δ of the factor f(n_p n_q) that multiplies the coupling term of each geminal in the REKS energy. | Concepts Coupling Δ and factor f |
| [`REKS_<L>_FON`](https://reksstudio.github.io/learn/reference/run-control/index.md#reks_l_fon) double | `-1.0` each | Lower bound on the free FON n_p of every geminal of one FON generation ([`reks_n_fon`](#row-reks_l_fon), [`reks_m_fon`](#row-reks_l_fon), …); negative disables it. | Solvers and control Lower bound on the FONs of a generation Diagnose FONs of a geminal invert Active space and catalog FON sets Fractional occupation numbers (FONs) |

### FON micro-solver {#fon-micro-solver}

[FON micro-solver](https://reksstudio.github.io/learn/reference/run-control/index.md#fon-micro)

| Option | Default | Meaning | Used in |
| - | - | - | - |
| `REKS_FON_MICRO_NR_MAXITER` int | `20` | Newton iteration cap per geminal block per SCF iteration. | |
| `REKS_FON_MICRO_LS_MAXITER` int | `20` | Armijo backtracking (step halving) cap inside one Newton step. | |
| `REKS_FON_MICRO_CONVERGENCE` double | `1e-12` | Step-norm convergence threshold. | |
| `REKS_FON_MICRO_MIN_EIGENVALUE` double | `1e-8` | Floor on the absolute eigenvalues of the reduced Hessian; negative curvature is flipped. | |
| `REKS_FON_MICRO_BOUNDARY_SKIN` double | `0.05` | A generation-0 multi-start seed landing within this distance of 0 or 2 counts as boundary-trapped and loses to an interior minimum. | |
| `REKS_FON_MIN` double | `1e-8` | Smallest distance m of any FON from 0 and 2, in (0, 1): SCF, FONs read from a file, SI-only FONs ([SI-only FONs](https://reksstudio.github.io/learn/concepts/index.md#si-only-fons)), CP-REKS. | Concepts SI-only FONs Fractional occupation numbers (FONs) `REKS_<L>_FON` |

### Convergence engines {#convergence-engines}

| Option | Default | Meaning | Used in |
| - | - | - | - |
| [`REKS_USE_TRAH`](https://reksstudio.github.io/learn/reference/run-control/index.md#reks_use_trah) bool | `false` | Second-order orbital solver: trust-region Newton (TRAH) over all orbital rotations with relaxed FONs, in place of GVB-DIIS. | I want to… Spin manifolds and J Singlets and triplets of linear H₄ · Singlets, triplets and the quintet of linear H₄ Solvers and control Second-order orbital solver (TRAH): linear H₄ Diagnose SCF oscillates or cycles Properties, gradients, couplings Environment terms Fractional occupation numbers (FONs) `REKS_<L>_FON` SCF convergence engines The three engines · `REKS_GVB_DIIS` Geminal delocalization `REKS_GEMINAL_DELOC` Properties SCF |
| [`REKS_GVB_DIIS`](https://reksstudio.github.io/learn/reference/run-control/index.md#reks_gvb_diis) bool | `true` | GVB-DIIS accelerator of the orbital optimization, in the formulation set by [`reks_diis_formulation`](#row-reks_diis_formulation). | SCF convergence engines The three engines · `REKS_USE_TRAH` |
| [`REKS_DIIS_FORMULATION`](https://reksstudio.github.io/learn/reference/run-control/index.md#reks_diis_formulation) `CFM`\|`ORBITAL` | `ORBITAL` | GVB-DIIS formulation: extrapolation of the orbital-rotation generators κ, or of the composite multishell Fock matrix (`CFM`). | Diagnose SCF oscillates or cycles SCF convergence engines The three engines · `REKS_GVB_DIIS` · `REKS_GVB_LEVEL_SHIFT` |
| [`REKS_GVB_DIIS_START`](https://reksstudio.github.io/learn/reference/run-control/index.md#reks_gvb_diis_start) int | `3` | First SCF iteration of GVB-DIIS; earlier iterations run the level-shifted burn-in. | SCF convergence engines The three engines |
| [`REKS_GVB_LEVEL_SHIFT`](https://reksstudio.github.io/learn/reference/run-control/index.md#reks_gvb_level_shift) double | `1.0` (CFM only) | Shell gap of the multishell Fock matrix in the `CFM` formulation of GVB-DIIS. | |

### Level shift {#level-shift}

| Option | Default | Meaning | Used in |
| - | - | - | - |
| [`LEVEL_SHIFT_ADAPT`](https://reksstudio.github.io/learn/reference/run-control/index.md#level_shift_adapt) bool | `true` | Adaptive base of the staircase level shift: decays while the orbitals are stable, grows back up to `level_shift` on swaps or strong mixing. | |

### GVB-DIIS conditioning chain (expert) {#gvb-diis-conditioning-chain-expert}

[GVB-DIIS conditioning chain (expert)](https://reksstudio.github.io/learn/reference/run-control/index.md#diis-conditioning)

| Option | Default | Meaning | Used in |
| - | - | - | - |
| `REKS_DIIS_COND_ANGLE_FILTER` | `true` | Enables the angle filter with stale-drop that prunes near-dependent and stale GVB-DIIS error vectors. | SCF convergence engines |
| `REKS_DIIS_COND_ANGLE_CUTOFF` | `0.1` | Angle-filter cutoff c_s: smallest sine of the angle to the kept differences for a GVB-DIIS error vector to stay. | SCF convergence engines |
| `REKS_DIIS_COND_STALE_DELTA` | `1e-4` | Stale-drop threshold δ: GVB-DIIS error vectors with norm above the newest norm / √δ are dropped; 0 switches it off. | SCF convergence engines |
| `REKS_DIIS_COND_KAPPA_BYPASS` | `1e9` | Condition number of the GVB-DIIS error matrix above which the SVD-conditioned solve replaces the plain bordered solve. | |
| `REKS_DIIS_COND_SVD_RCOND` | `1e-8` | Relative singular-value cutoff of the SVD-conditioned GVB-DIIS solve. | |
| `REKS_DIIS_COND_COEFF_NORM_MAX` | `1e3` | Bound c_max on the GVB-DIIS coefficient norm \|c\|², also used by the angle filter to drop near-duplicate error vectors. | SCF convergence engines |
| `REKS_DIIS_COND_TIKHONOV` | `true` | Enables the Tikhonov ridge on the SVD-conditioned GVB-DIIS solve. | |
| `REKS_DIIS_COND_TIKHONOV_SCALE` | `0.0` | Ridge magnitude of the Tikhonov-regularized GVB-DIIS SVD solve; 0 applies no ridge. | |

### GVB-DIIS monitors (expert) {#gvb-diis-monitors-expert}

[GVB-DIIS monitors (expert)](https://reksstudio.github.io/learn/reference/run-control/index.md#diis-monitors)

| Option | Default | Meaning | Used in |
| - | - | - | - |
| `REKS_DIIS_MON_NONMONOTONE_M` | `3` | Depth M of the energy reference of the GVB-DIIS no-progress monitor: min E_SA over the last M iterations; 1 = monotone. | |
| `REKS_GVB_GATE_STREAK` | `2` | Consecutive iterations meeting the energy and gradient thresholds before GVB-DIIS reports convergence. | SCF convergence engines The three engines |
| `REKS_DIIS_GUARD_LATCH_GRACE` | `3` | Consecutive iterations without a basin transition after which the GVB-DIIS basin-transition detector clears its latch. | |
| `REKS_DIIS_MON_PROGRESS_EPS` | `1e-2` | Sufficient-decrease fraction ε: a GVB-DIIS iterate counts as progress only if ‖g_orb‖ ≤ (1 − ε) × best ‖g_orb‖. | |
| `REKS_DIIS_FON_BRANCH_CUTOFF` | `0.1` | Largest FON change from the best iterate at or above which an energy drop below it counts as a GVB-DIIS basin transition. | |
| `REKS_DIIS_RESTART_BUDGET` | `2` | GVB-DIIS monitor restarts without sufficient improvement after which the monitor is silent until the best iterate improves. | |
| `REKS_DIIS_MON_CYCLE` | `true` | Enables the GVB-DIIS no-progress / step-cap monitor, which restarts the base map at the current orbitals. | |
| `REKS_DIIS_MON_CYCLE_WINDOW` | `12` | Iterations without an E_SA descent or a sufficient ‖g_orb‖ decrease before the GVB-DIIS cycle monitor restarts. | |
| `REKS_DIIS_MON_CYCLE_CAP_STREAK` | `3` | Consecutive `ORBITAL` step-cap hits before the GVB-DIIS cycle monitor restarts. | |
| `REKS_DIIS_ORB_BASE_MAP_DAMP` | `0.6` | Damping α of the `ORBITAL` GVB-DIIS Newton step from the re-anchored frame after a restart. | |

### Geminal delocalization {#geminal-delocalization}

| Option | Default | Meaning | Used in |
| - | - | - | - |
| [`REKS_GEMINAL_DELOC`](https://reksstudio.github.io/learn/reference/run-control/index.md#reks_geminal_deloc) bool | `false` | After the SCF, rotates generation-0 pairs past the IPR midpoint to their IPR minimum and reconverges; kept if lower in E_SA. | Solvers and control Delocalizing localized active orbitals Diagnose A lower ensemble energy from another start · Active orbitals localize on one fragment Properties, gradients, couplings `SI_REKS_ENV_STATE` Geminal delocalization Reading the output `REKS_MOLDEN_FOR` |

### Reporting {#reporting}

| Option | Default | Meaning | Used in |
| - | - | - | - |
| [`REKS_REPORT_LEVEL`](https://reksstudio.github.io/learn/reference/output/index.md#reks_report_level) int (1–5) | `2` | Verbosity of the REKS output, 1–5: from the SCF trace and energetics up to per-iteration solver traces and intermediate matrices. | Concepts SI Hamiltonian and overlap · Coupling damping below 100 % exact exchange Diagnose SCF hits MAXITER or continues unconverged · FON 2.000000 / 0.000000 where 1 / 1 is expected, pinned at a bound · Ghost states and a collapsed SI spectrum SA pool and SI cassettes `SI_REKS_DH` Properties, gradients, couplings `REKS_CPREKS_CONV` Fractional occupation numbers (FONs) `REKS_<L>_FON` SCF convergence engines Reading the output Print order · Run report Properties Rules for all entries · SSR states · Unrelaxed state and transition properties · Relaxed properties and EKT |
| [`REKS_MOLDEN_FOR`](https://reksstudio.github.io/learn/reference/output/index.md#reks_molden_for) array | `NO` | Molden file families written with `MOLDEN_WRITE` besides the SA-REKS orbitals: natural, transition, difference, Dyson orbitals. | Reading the output Files Properties Unrelaxed state and transition properties · Relaxed properties and EKT |
