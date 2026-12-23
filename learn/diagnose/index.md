# Diagnose — REKS Studio Learn

HTML: <https://reksstudio.github.io/learn/diagnose/>

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

[Learn](https://reksstudio.github.io/learn/index.md) › Diagnose

# Diagnose

## Diagnose {#diagnose}

Each entry is headed by what the output prints or the value observed, then what to do. A converged SCF can still show several of them. A problem not in this list: [Documentation, Contact](https://reksstudio.github.io/docs/index.md#contact).

### One pair at n ≈ 2 / 0 in a larger active space {#diag-one-pair-closed}

Not by itself an error: the outer π pair of butadiene has n<sub>a</sub> = 1.999999 ([Check the solution](https://reksstudio.github.io/learn/procedure/index.md#check-solution)). Check that every index of `Pairing scheme 0` belongs to the inspected set ([SCF converges instantly to a wrong energy after a restart](#diag-wrong-window)).

### A lower ensemble energy from another start {#diag-lower-esa}

E<sub>SA</sub> of different starts is not a criterion: the intended solution can lie above or below the other one ([Check the solution](https://reksstudio.github.io/learn/procedure/index.md#check-solution)). Compare the active set, the symmetry of the charges and the FONs. E<sub>SA</sub> decides only between two solutions in the same active set whose orbitals differ by a rotation within it, as in [`REKS_GEMINAL_DELOC`](https://reksstudio.github.io/learn/reference/run-control/index.md#reks_geminal_deloc) ([Active orbitals localize on one fragment](#diag-localized)); with a different active set, as with `HOMO-2` in the butadiene window ([Window, measured](https://reksstudio.github.io/learn/path/p4/index.md#window-measured)), it does not.

### SCF converges instantly to a wrong energy after a restart {#diag-wrong-window}

The active-window orbitals of the loaded `.wfn.npy` landed in the wrong columns. Observed (linear H₄, BH\&HLYP/6-31G, restart from a run with E = −1.88445354755929 E<sub>h</sub>): the window `['HOMO-1', 'HOMO', 'LUMO+1', 'LUMO+2']` puts 5A into the active space and leaves 3A virtual; the setup lists `Active MO indices` 1A–4A, the FONs sit at 2 and 0, and the energy is 0.32 E<sub>h</sub> higher:

```log
GUESS READ: active window ['HOMO-1', 'HOMO', 'LUMO+1', 'LUMO+2'] -> MO columns [0, 1, 2, 3] (swaps [(2, 3), (3, 4)])
[...]
      Pairing scheme 0: (a,d) & (b,c) = (1A,5A) & (2A,4A)

       1A     -0.403994  (a)    n0_a =  2.000000    m0_a =  2.000000
       2A     -0.317491  (b)    n0_b =  1.999750    m0_b =  1.999273
       4A     -0.019252  (c)    n0_c =  0.000250    m0_c =  0.000727
       5A      0.753419  (d)    n0_d =  0.000000    m0_d =  0.000000

    Virtual (4):
[...]
       3A     -0.109679     6A      0.863478     7A      0.915723
[...]
@REKS Final Energy:    -1.56168292643458
```

Check the active set ([Check the solution](https://reksstudio.github.io/learn/procedure/index.md#check-solution)), also after a cold start (s-trans-butadiene REKS(4,4): setup 14A–17A, pairs `(13A,17A) & (15A,16A)`); for a REKS restart file, compare the final energy with that of the run that wrote the orbitals. Inspect the Molden file, fix the window ([`GUESS_ACTIVE_WINDOW`](https://reksstudio.github.io/learn/reference/run-control/index.md#guess_active_window)) and restart from the original seed file, not from the file of the wrong run: a file written by REKS holds the active orbitals in slot order, so `HOMO-k` and `LUMO+k` count active slots and an integer is a column of that file. The H₄ example:

| `restart_file` | Window | E<sub>SA</sub> / E<sub>h</sub> |
| - | - | - |
| original | `['HOMO-1', 'HOMO', 'LUMO', 'LUMO+1']` | −1.884453547559 |
| of the wrong run | `['HOMO-1', 'HOMO', 'LUMO', 'LUMO+1']` | −1.561682926434 (`swaps []`) |
| of the wrong run | `[0, 1, 4, 2]` | −1.884453547559 |

### SCF hits `MAXITER` or continues unconverged {#diag-maxiter}

`MAXITER` defaults to 100 SCF iterations. With the default `FAIL_ON_MAXITER` true the run stops with `Failed to converge.` and an `SCFConvergenceError`. With `FAIL_ON_MAXITER` false the trace ends as below (H₄, `maxiter` 2); SI, properties and files follow on the unconverged orbitals, and the wavefunction is returned.

```log
 @REKS iter   2:    -1.88215688187835   -9.95203e-02   6.94065e-03 SHIFT
[...]
Energy and/or wave function did not converge, but proceeding anyway.
```

Save it with `wfn.to_file(...)` and restart from it rather than starting over ([Restart mechanism](https://reksstudio.github.io/learn/reference/run-control/index.md#restart)). Raise `MAXITER`, or raise [`REKS_REPORT_LEVEL`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_report_level) to 4 to see which GVB-DIIS monitor (no-progress and step-cap restart, basin transition) fires repeatedly ([SCF convergence engines](https://reksstudio.github.io/learn/reference/run-control/index.md#scf-engines)).

### SCF oscillates or cycles {#diag-oscillation}

The GVB-DIIS monitor ([SCF convergence engines](https://reksstudio.github.io/learn/reference/run-control/index.md#scf-engines)) restarts such runs. If that stays unproductive, use the second-order solver ([`REKS_USE_TRAH`](https://reksstudio.github.io/learn/reference/run-control/index.md#reks_use_trah)) from orbitals that hold the pairs, or switch [`REKS_DIIS_FORMULATION`](https://reksstudio.github.io/learn/reference/run-control/index.md#reks_diis_formulation) between `"ORBITAL"` and `"CFM"`.

### FONs of a geminal invert {#diag-fon-inverted}

`Post-Iterations` prints n<sub>p</sub> \< n<sub>q</sub> for a geminal of generation ≥ 1 (generation 0: [Fractional occupation numbers (FONs)](https://reksstudio.github.io/learn/reference/run-control/index.md#fons)). Set a floor of `1.0` on its generation ([`REKS_<L>_FON`](https://reksstudio.github.io/learn/reference/run-control/index.md#reks_l_fon)).

### FON 2.000000 / 0.000000 where 1 / 1 is expected, pinned at a bound {#diag-fon-pinned}

`Post-Iterations` prints `n0_a = 2.000000`, `n0_b = 0.000000` (or the reverse), `gradient()` at [`REKS_REPORT_LEVEL`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_report_level) ≥ 4 prints `[GRAD-FON] … pinned`, and equivalent atoms carry different charges: the cold-start solution of [P3. Seed orbitals](https://reksstudio.github.io/learn/path/p3/index.md#p3), from a run without a seed or from a localized one; the RKS seed gives n 1/1 ([Check the solution](https://reksstudio.github.io/learn/procedure/index.md#check-solution)). A cold start (BH\&HLYP/6-31G) lands on n 2/0 or 1/1 from run to run.

Seed from an RKS run at the same geometry ([Seed orbitals](https://reksstudio.github.io/learn/procedure/index.md#seed-orbitals)) or from a neighbouring geometry ([Restart mechanism](https://reksstudio.github.io/learn/reference/run-control/index.md#restart)), check the solution ([Check the solution](https://reksstudio.github.io/learn/procedure/index.md#check-solution)) and compare the FON columns between runs; geminals entering only SI configurations can also lie at the bound ([FONs of the SI-only geminals](https://reksstudio.github.io/learn/reference/properties/index.md#si-fons)). Optimizations: [Check the optimization](https://reksstudio.github.io/learn/branch/dynamics/index.md#check-optimization).

### Active orbitals localize on one fragment {#diag-localized}

Each orbital of a pair sits on one centre, as from a localized seed of 90° C₂H₄ (BH\&HLYP/6-31G, the delocalized pair rotated by 45°: n 0/2, E<sub>SA</sub> 10.8 mE<sub>h</sub> above the rotated solution in `REKS Geminal Delocalization` of [`REKS_GEMINAL_DELOC`](https://reksstudio.github.io/learn/reference/run-control/index.md#reks_geminal_deloc)). Set [`REKS_GEMINAL_DELOC`](https://reksstudio.github.io/learn/reference/run-control/index.md#reks_geminal_deloc): `REKS Geminal Delocalization` lists the pairs rotated to their IPR minimum and whether the SCF from them is kept (lower E<sub>SA</sub>).

### Unknown configuration name or type {#diag-unknown-token}

The error lists every valid type and name of the manifold the block is bound to, here `REKS(4,4)`, 2S = 0; it is generated from the same catalog ([Active space and catalog](https://reksstudio.github.io/learn/reference/index.md#catalog)):

```log
Unknown REKS config token 'BOGUS'. Use the keyword 'full', 'sps', 'single-scheme[:N]', 'mixed-scheme[:N]', a name pattern with '*' or '?', a config type (PPS, OSS, DES, OSS_DES, DDES, DOSS_SPS), or a config name (PPS1, PPS2, OSS1, OSS2, OSS3, OSS4, DES1, DES2, DES3, DES4, OSS_DES1, OSS_DES2, OSS_DES3, OSS_DES4, DDES1, DDES2, DOSS_SPS_0, DOSS_SPS_1).
```

### Active space fails to load {#diag-catalog}

No catalog file exists for that active space; the error `REKS active space [N=…, M=…] is not installed. Installed catalogs: …` lists the installed ones ([Active space and catalog](https://reksstudio.github.io/learn/reference/index.md#catalog)). `layout fingerprint mismatch (this build reads catalog format 31-b)`: a catalog written for another Psi4 revision.

### Ghost states and a collapsed SI spectrum {#diag-ghost-states}

Compare `Independent states` (on the Davidson path r of `Computed states k of r`) with `Configurations` and the null modes, and E(S0) with `@REKS Final Energy` ([SI Hamiltonian and overlap](https://reksstudio.github.io/learn/reference/properties/index.md#si-matrices)).

In large active spaces the SI configurations can be nearly linearly dependent. An overlap direction just above the cutoff σ = c · s<sub>max</sub> (c = [`SI_REKS_OVERLAP_CUTOFF`](https://reksstudio.github.io/learn/reference/index.md#si_reks_overlap_cutoff)) may then give a spurious lowest root, most often with several FONs at the bound (n ≈ 2 / 0). Signs, all in the output:

1. The lowest root lies tens to thousands of E<sub>h</sub> below E<sub>SA</sub> (`@REKS Final Energy`); in the runs of this manual it lies at most 0.51 E<sub>h</sub> below.
2. A `Ghost states` line next to the lowest root, and `Computed states k of r` with k below the count requested by [`SI_REKS_STORE_STATES`](https://reksstudio.github.io/learn/reference/index.md#si_reks_store_states) / [`SI_REKS_REPORT_STATES`](https://reksstudio.github.io/learn/reference/index.md#si_reks_report_states): the physical roots lie more than 100 E<sub>h</sub> above the spurious one and are removed as ghost roots.
3. The lowest root is led by one or two configurations, or by pairs with overlap 1.00 in the table below it (printed from [`REKS_REPORT_LEVEL`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_report_level) 3).

Sign 1 can occur alone: the physical roots then follow above the spurious one.

Remedy: raise the cutoff, e.g. [`"si_reks_overlap_cutoff": 1e-4`](https://reksstudio.github.io/learn/reference/options/index.md#row-si_reks_overlap_cutoff). Check: the lowest physical roots with and without the raised cutoff agree within a few 10<sup>−4</sup> E<sub>h</sub>. The rank r in `span r dimensions` drops and caps the number of roots. In the hexatriene REKS(6,6) cassettes of this manual 1e-4 removes no further mode and changes no root (≤ 2 × 10<sup>−12</sup> E<sub>h</sub>, the last printed decimals). The cutoff is relative to s<sub>max</sub>; no single value is shown to suit every active space.

### Quasi-degenerate roots {#diag-quasi-degenerate}

[`SI_REKS_GRAD`](https://reksstudio.github.io/learn/reference/options/index.md#row-si_reks_grad) follows a root by index. The gap of the followed pair is printed in the `NAC` header ([Nonadiabatic coupling vectors](https://reksstudio.github.io/learn/reference/properties/index.md#nac)) and in the CI-topography header when it is below [`REKS_CI_TOPOGRAPHY_GAP`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_ci_topography_gap) ([Conical-intersection topography](https://reksstudio.github.io/learn/reference/properties/index.md#ci-topography)); compare the leading configurations of the followed root in `Adiabatic states` between runs.
