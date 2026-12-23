# Solvers and control — REKS Studio Learn

HTML: <https://reksstudio.github.io/learn/branch/solvers/>

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

[Learn](https://reksstudio.github.io/learn/index.md) › Solvers and control

# Solvers and control

## Solvers and control {#branch-solvers}

SCF engines ([SCF convergence engines](https://reksstudio.github.io/learn/reference/run-control/index.md#scf-engines)), FON bounds ([Fractional occupation numbers (FONs)](https://reksstudio.github.io/learn/reference/run-control/index.md#fons)), geminal delocalization ([Geminal delocalization](https://reksstudio.github.io/learn/reference/run-control/index.md#geminal-deloc)), the SI eigensolver ([SI eigensolver](https://reksstudio.github.io/learn/concepts/index.md#si-solver)), SA pools and cassettes ([SA pool and SI cassettes](https://reksstudio.github.io/learn/reference/index.md#selecting)), restarts and projection ([Guesses and restarts](https://reksstudio.github.io/learn/reference/run-control/index.md#guesses)).

### Four SI cassettes from one SCF {#case-cassettes-h4}

**How much does the choice of cassette change the states?**

Input: [`reks44_h4_cassettes.py`](https://reksstudio.github.io/inputs/reks44_h4_cassettes.py.txt); charge 0, multiplicity 1; new file

Active space: catalog `reks44` = REKS(4,4); 2 pairs; 2S = 0 (18 configurations), 2 (11 configurations), 4 (1 configuration)

SA: [`sa_reks_configs`](https://reksstudio.github.io/learn/reference/options/index.md#row-sa_reks_configs) `["PPS1", "OSS1", "OSS2"]`; [`sa_reks_weights`](https://reksstudio.github.io/learn/reference/options/index.md#row-sa_reks_weights) `[0.5, 0.25, 0.25]`

SI: [`si_reks_configs`](https://reksstudio.github.io/learn/reference/options/index.md#row-si_reks_configs) `[[["PPS1", "PPS2", "OSS1", "OSS2"], ["single-scheme"], ["mixed-scheme"], ["full"]]]`

```python
"""SI-SA-REKS(4,4) of linear H4 (H-H 0.9 A), HF/STO-3G: explicit SA pool and weights, four SI cassettes."""
import psi4

psi4.set_output_file("reks44_h4_cassettes.out", False)
psi4.set_memory("1 GB")

r = 0.9
psi4.geometry(f"""
0 1
H 0 0 0
H 0 0 {r}
H 0 0 {2 * r}
H 0 0 {3 * r}
symmetry c1
""")

psi4.set_options({
    "basis":           "sto-3g",
    "reference":       "reks",
    "reks":            [4, 4],
    "sa_reks_configs": ["PPS1", "OSS1", "OSS2"],
    "sa_reks_weights": [0.5, 0.25, 0.25],
    "si_reks_configs": [[["PPS1", "PPS2", "OSS1", "OSS2"], ["single-scheme"], ["mixed-scheme"], ["full"]]],
})
e_sa, wfn = psi4.energy("scf", return_wfn=True)
print(f"E(SA) = {e_sa:.10f}")
for k in range(4):
    print(f"cassette {k}:", wfn.array_variable(f"SSR TOTAL ENERGIES (IN CASSETTE {k})").np.ravel()[:3])
```

Look at: the four `Adiabatic states` blocks and `Alternative configuration lists`

Output: S0 of cassette 1 -2.140622335856 E<sub>h</sub>; of cassette 2 -2.143592670888 E<sub>h</sub>; of cassette 3 -2.157804217606 E<sub>h</sub>

Check: one E<sub>SA</sub>; one `Adiabatic states` block per cassette; S0 of each later cassette matched to the first in `Alternative configuration lists`

```log
=> Alternative configuration lists <=

   State           E [Eh]  E-E(S0) [eV]  E-E(S0) [kcal/mol]  E-E(own lowest) [eV]  Closest in cassette 0  dE_exc - closest [eV]   Main configurations (w_j in %)
   -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
   S0[1]  -2.140622335856        -0.418               -9.63                 0.000  S0 (99 %)                              0.000   PPS1(98.9); DOSS_SPS_1(1.0) 1A(a)->3A(c), 2A(b)->4A(d); DES2(0.1) 2A(b),2A(b)->3A(c),3A(c)
   S1[1]  -1.578546559103        14.877              343.08                15.295  S1 (100 %)                             0.326   OSS2(99.5) 2A(b)->3A(c); OSS1(0.3) 1A(a)->4A(d); OSS_DES1(0.1) 1A(a),1A(a)->4A(d),4A(d), 2A(b)->3A(c)
   S2[1]  -1.311136456215        22.154              510.88                22.571  -                                          -   DES2(94.3) 2A(b),2A(b)->3A(c),3A(c); DOSS_SPS_1(5.0) 1A(a)->3A(c), 2A(b)->4A(d); DDES1(0.3) 1A(a),1A(a)->4A(d),4A(d), 2A(b),2A(b)->3A(c),3A(c)
   S3[1]  -0.759700282426        37.159              856.91                37.577  S2 (99 %)                              0.269   OSS1(99.0) 1A(a)->4A(d); OSS_DES2(0.7) 1A(a)->4A(d), 2A(b),2A(b)->3A(c),3A(c); OSS2(0.3) 2A(b)->3A(c)
   S4[1]  -0.316996802406        49.206             1134.71                49.623  -                                          -   DOSS_SPS_0(68.2) 1A(a)->4A(d), 2A(b)->3A(c); DOSS_SPS_1(27.9) 1A(a)->3A(c), 2A(b)->4A(d); DES1(2.1) 1A(a),1A(a)->4A(d),4A(d)
   S0[2]  -2.143592670888        -0.499              -11.50                 0.000  S0 (98 %)                              0.000   PPS1(98.5); DOSS_SPS_1(0.9) 1A(a)->3A(c), 2A(b)->4A(d); OSS3(0.3) 1A(a)->3A(c)
   S1[2]  -1.575184105930        14.969              345.19                15.467  S1 (100 %)                             0.499   OSS2(99.7) 2A(b)->3A(c); OSS1(0.3) 1A(a)->4A(d)
   S2[2]  -1.475834553803        17.672              407.53                18.171  -                                          -   OSS3(53.3) 1A(a)->3A(c); DES2(39.0) 2A(b),2A(b)->3A(c),3A(c); OSS4(5.3) 2A(b)->4A(d)
   S3[2]  -1.222179421667        24.574              566.70                25.073  -                                          -   DES2(50.3) 2A(b),2A(b)->3A(c),3A(c); OSS3(43.3) 1A(a)->3A(c); DOSS_SPS_1(3.7) 1A(a)->3A(c), 2A(b)->4A(d)
   S4[2]  -0.949704282396        31.989              737.68                32.487  -                                          -   OSS4(89.2) 2A(b)->4A(d); DES2(4.9) 2A(b),2A(b)->3A(c),3A(c); DOSS_SPS_0(2.7) 1A(a)->4A(d), 2A(b)->3A(c)
   S0[3]  -2.157804217606        -0.885              -20.41                 0.000  S0 (97 %)                              0.000   PPS1(49.1); PPS2(48.3); DOSS_SPS_1(1.1) 1A(a)->3A(c), 2A(b)->4A(d)
   S1[3]  -1.578546559103        14.877              343.08                15.762  S1 (100 %)                             0.794   OSS2(99.5) 2A(b)->3A(c); OSS1(0.3) 1A(a)->4A(d); OSS_DES1(0.1) 1A(a),1A(a)->4A(d),4A(d), 2A(b)->3A(c)
   S2[3]  -1.556892128760        15.466              356.66                16.352  -                                          -   OSS3(46.2) 1A(a)->3A(c); DES2(35.6) 2A(b),2A(b)->3A(c),3A(c); DES3(7.7) 1A(a),1A(a)->3A(c),3A(c)
   S3[3]  -1.243261461584        24.001              553.47                24.886  -                                          -   OSS3(45.4) 1A(a)->3A(c); DES2(44.7) 2A(b),2A(b)->3A(c),3A(c); OSS4(4.7) 2A(b)->4A(d)
   S4[3]  -0.994944258185        30.758              709.29                31.643  -                                          -   OSS4(77.0) 2A(b)->4A(d); DES2(10.4) 2A(b),2A(b)->3A(c),3A(c); DOSS_SPS_0(4.9) 1A(a)->4A(d), 2A(b)->3A(c)
   -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
   Closest = state of the first list of largest weight overlap sum_j min(w_j(A), w_j(B)) >= 50 %
   (configurations of |S| >= 0.95 merged); dE_exc = E-E(own lowest).
```

Why

Each cassette is its own eigenproblem in the same SA orbitals ([SI cassette](https://reksstudio.github.io/learn/concepts/index.md#si-cassette)); `single-scheme` and `mixed-scheme` are bulk tokens ([Bulk tokens and pattern syntax](https://reksstudio.github.io/learn/reference/index.md#bulk-tokens)). The run is described in [Explicit SA pool and SI cassettes](https://reksstudio.github.io/learn/reference/index.md#explicit-input).

### Scan with restarts: linear H₄ {#case-scan-h4}

**How does one point seed the next?**

Input: [`reks44_h4_scan.py`](https://reksstudio.github.io/inputs/reks44_h4_scan.py.txt); new file

Active space: catalog `reks44` = REKS(4,4); 2 pairs; 2S = 0 (18 configurations), 2 (11 configurations), 4 (1 configuration)

SA, SI: defaults ([SA-REKS ensemble and weights](https://reksstudio.github.io/learn/concepts/index.md#sa-ensemble), [SI cassette](https://reksstudio.github.io/learn/concepts/index.md#si-cassette))

```python
"""REKS(4,4) scan of linear H4, BH&HLYP/6-31G: the first point reads an RKS seed at its geometry, each further point
the REKS orbitals of the previous one."""
import psi4

psi4.set_output_file("reks44_h4_scan.out", False)
psi4.set_memory("1 GB")


def h4(r):
    return psi4.geometry(f"H 0 0 0\nH 0 0 {r}\nH 0 0 {2 * r}\nH 0 0 {3 * r}\nsymmetry c1")


psi4.set_options({"basis": "6-31g", "scf_type": "pk"})
h4(1.4)
e, wfn = psi4.energy("bhhlyp", return_wfn=True)                     # RKS seed of the first point
wfn.to_file("h4_rks.wfn")
psi4.core.clean()

psi4.set_options({"reference": "reks", "reks": [4, 4]})
restart = {"restart_file": "h4_rks.wfn.npy"}
for r in (1.4, 1.5, 1.6):
    h4(r)
    e, wfn = psi4.energy("bhhlyp", return_wfn=True, **restart)
    wfn.to_file(f"h4_{r}.wfn")
    restart = {"restart_file": f"h4_{r}.wfn.npy"}
    psi4.core.clean()
    print(f"R = {r}  E(SA) = {e:.10f}")
```

Look at: `Reading orbitals from file` at every point, and `FON sets restored from the saved wavefunction:` in `Pre-Iterations` at every point after the first ([Restart mechanism](https://reksstudio.github.io/learn/reference/run-control/index.md#restart))

Output: second point: restored n<sub>b</sub> = 1.969932; E<sub>SA</sub> = -1.89532718909973 E<sub>h</sub>

Check: the first point reads the RKS seed at its geometry; every further point reads the REKS orbitals and FON sets of the previous one

```log
Reading orbitals from file .../reks44_h4_scan.npy, following orbitals to the new
geometry (diabatic transport: fixed MO coefficients + block Lowdin).
[...]
SCF Guess: REKS orbitals restored from previous computation.

    FON sets restored from the saved wavefunction:
    n0: n0_a = 1.999995, n0_b = 1.969932;
    m0: m0_a = 1.999994, m0_b = 1.927135.
[...]
@REKS Final Energy:    -1.89532718909973
```

Why

`restart_file` sets `GUESS READ`; a REKS restart file restores the orbitals and the FON sets of the run that wrote it ([Restart mechanism](https://reksstudio.github.io/learn/reference/run-control/index.md#restart)). The first point is seeded like any first calculation ([Seed orbitals](https://reksstudio.github.io/learn/procedure/index.md#seed-orbitals)).

### Small basis first: 6-31G(d) to cc-pVTZ {#case-basis-c2h4}

**How is a converged solution carried into a larger basis?**

Input: [`first_c2h4_90_basis.py`](https://reksstudio.github.io/inputs/first_c2h4_90_basis.py.txt); charge 0, multiplicity 1

Active space: catalog `reks22` = REKS(2,2); 1 pair; 2S = 0 (3 configurations), 2 (1 configuration)

SA, SI: defaults ([SA-REKS ensemble and weights](https://reksstudio.github.io/learn/concepts/index.md#sa-ensemble), [SI cassette](https://reksstudio.github.io/learn/concepts/index.md#si-cassette))

```python
"""SSR(2,2) of 90-degree twisted ethylene, BH&HLYP/cc-pVTZ, read from the 6-31G(d) REKS orbitals.  # changed
python first_c2h4_90.py rks; python first_c2h4_90.py reks   -> first_c2h4_90_reks.wfn.npy  # changed
python first_c2h4_90_basis.py                              -> REKS(2,2) in cc-pVTZ, projected from 6-31G(d)"""  # changed
import psi4

psi4.set_output_file("first_c2h4_90_basis.out", False)  # changed
psi4.set_memory("2 GB")

psi4.geometry("""
0 1
C   0.000000   0.000000   0.665000
C   0.000000   0.000000  -0.665000
H   0.000000   0.920840   1.231300
H   0.000000  -0.920840   1.231300
H   0.920840   0.000000  -1.231300
H  -0.920840   0.000000  -1.231300
symmetry c1
""")
psi4.set_options({"basis": "cc-pvtz", "scf_type": "pk"})  # changed

psi4.set_options({"reference": "reks", "reks": [2, 2]})
e_sa, wfn = psi4.energy("bhhlyp", return_wfn=True, restart_file="first_c2h4_90_reks.wfn.npy")  # changed
print(f"E(SA) = {e_sa:.10f}")
```

Highlighted: changed from [Twisted ethylene, REKS(2,2)](https://reksstudio.github.io/learn/path/p2/index.md#case-c2h4-90); removed:

```python
"""SSR(2,2) of 90-degree twisted ethylene, BH&HLYP/6-31G(d), seeded from RKS orbitals.
python first_c2h4_90.py rks   -> RKS orbitals: first_c2h4_90_rks.wfn.npy + Molden file to inspect
python first_c2h4_90.py reks  -> REKS(2,2) from them: first_c2h4_90_reks.wfn.npy"""
import sys
stage = sys.argv[1]
psi4.set_output_file(f"first_c2h4_90_{stage}.out", False)
psi4.set_options({"basis": "6-31g(d)", "scf_type": "pk"})
if stage == "rks":
    psi4.set_options({"molden_write": True})
    e, wfn = psi4.energy("bhhlyp", return_wfn=True)
    wfn.to_file("first_c2h4_90_rks.wfn")
    print(f"E(RKS) = {e:.10f}")
else:
    e_sa, wfn = psi4.energy("bhhlyp", return_wfn=True, restart_file="first_c2h4_90_rks.wfn.npy")
    wfn.to_file("first_c2h4_90_reks.wfn")
    print("SSR states:", wfn.array_variable("SSR TOTAL ENERGIES").np.ravel()[:3])
```

Look at: the projection line of `Pre-Iterations` and the FON line

Output: n<sub>a</sub> = n<sub>b</sub> = 1.000000; E<sub>SA</sub>(cc-pVTZ) = -78.40240915031009 E<sub>h</sub>

Check: `Computing basis projection from 6-31G(D) to CC-PVTZ`; FONs 1/1 as in 6-31G(d)

```log
Computing basis projection from 6-31G(D) to CC-PVTZ
[...]
      Pairing scheme 0: (a,b) = (9A,8A)

       9A     -0.214019  (a)    n0_a =  1.000000
       8A     -0.214019  (b)    n0_b =  1.000000
[...]
@REKS Final Energy:   -78.40240915031009
```

Why

`BASIS_GUESS` stops a REKS run; the REKS orbitals read with `restart_file` are projected onto the target basis pair by pair ([Scans](https://reksstudio.github.io/learn/procedure/index.md#first-scans)).

### Second-order orbital solver (TRAH): linear H₄ {#case-trah-h4}

**How is the second-order orbital solver switched on?**

Input: [`reks44_h4_heisenberg.dat`](https://reksstudio.github.io/inputs/reks44_h4_heisenberg.dat.txt); charge 0, multiplicity 1; new file

Active space: catalog `reks44` = REKS(4,4); 2 pairs; 2S = 0 (18 configurations), 2 (11 configurations), 4 (1 configuration)

SA: [`sa_reks_extra`](https://reksstudio.github.io/learn/reference/options/index.md#row-sa_reks_extra) `[[1, 1, 1, 1, 0, 0, 0, 0]]`

SI: [`si_reks_configs`](https://reksstudio.github.io/learn/reference/options/index.md#row-si_reks_configs) `[[[full]], [[full]], [[full]]]`

```psithon
#! SI-SA-REKS(4,4) of linear H4 (R = 1.6 A), BH&HLYP/6-31G: default SA pool + all-alpha determinant,
#! full SI cassettes on 2S = 0, 2, 4. Prints the Spin-state energetics table (J for H = -2J S_A.S_B).

molecule h4 {
0 1
H 0.0 0.0 0.0
H 0.0 0.0 1.6
H 0.0 0.0 3.2
H 0.0 0.0 4.8
symmetry c1
}

set {
  basis            6-31g
  scf_type         pk
  reference        reks
  reks             [4, 4]
  reks_use_trah    true
  guess            sad
  maxiter          150
  e_convergence    1e-10
  d_convergence    1e-8
  sa_reks_extra    [[1, 1, 1, 1, 0, 0, 0, 0]]
  si_reks_configs  [[[full]], [[full]], [[full]]]
}

energy('bhhlyp')
```

Look at: the trace tag of every line of `Iterations` ([The three engines](https://reksstudio.github.io/learn/reference/run-control/index.md#engines)) and the line `TRAH: N points evaluated, …` after the SCF

Output: E<sub>SA</sub> = -1.88260910653216 E<sub>h</sub>; points: 5

Check: every iteration tagged `TRAH`

Try: set [`reks_use_trah`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_use_trah) to `false`: the tags become `SHIFT` and `ORB-GVB-DIIS`; compare E<sub>SA</sub> and the number of iterations

```log
==> Iterations <==

|g|_F/nmo = ||g_orb||_F / nmo, SA-REKS orbital gradient.

                      Total Energy        Delta E       |g|_F/nmo

 @REKS iter SAD:    -1.74203004273863   -1.74203e+00   0.00000e+00
 @REKS iter   1:    -1.88007555350453   -1.38046e-01   8.67400e-03 TRAH
 @REKS iter   2:    -1.88247055169487   -2.39500e-03   2.64632e-03 TRAH
 @REKS iter   3:    -1.88260862814899   -1.38076e-04   1.72082e-04 TRAH
 @REKS iter   4:    -1.88260910653099   -4.78382e-07   2.58895e-07 TRAH
 @REKS iter   5:    -1.88260910653216   -1.17417e-12   3.25241e-09 TRAH

Energy and wave function converged.
[...]
@REKS Final Energy:    -1.88260910653216
[...]
TRAH: 5 points evaluated, 0 of them rejected, 8 products of the orbital Hessian.
```

Why

[`reks_use_trah`](https://reksstudio.github.io/learn/reference/options/index.md#row-reks_use_trah) true replaces GVB-DIIS for the entire SCF ([The three engines](https://reksstudio.github.io/learn/reference/run-control/index.md#engines)). The solver converges to the stationary point next to the starting orbitals ([`REKS_USE_TRAH`](https://reksstudio.github.io/learn/reference/run-control/index.md#reks_use_trah)).

### Lower bound on the FONs of a generation {#case-fon-bound}

**How is an inverting FON held?**

* **Input:** input will be added

* **System:** system to be chosen

* **Output:** to be computed

* **Orbitals:** orbitals will be shown

* **Check:** `Post-Iterations` prints the free FON at or above the bound ([Fractional occupation numbers (FONs)](https://reksstudio.github.io/learn/reference/run-control/index.md#fons))

Why

Each generation has its own lower bound on its free FON ([`REKS_<L>_FON`](https://reksstudio.github.io/learn/reference/run-control/index.md#reks_l_fon)); an inverted pair: [FONs of a geminal invert](https://reksstudio.github.io/learn/diagnose/index.md#diag-fon-inverted).

### Delocalizing localized active orbitals {#case-deloc}

**How are active orbitals that sit on one centre each rotated back?**

* **Input:** input will be added

* **System:** system to be chosen

* **Output:** to be computed

* **Orbitals:** orbitals will be shown

* **Check:** `REKS Geminal Delocalization` lists the rotated pairs and whether the SCF from them is kept ([`REKS_GEMINAL_DELOC`](https://reksstudio.github.io/learn/reference/run-control/index.md#reks_geminal_deloc))

Why

Symptom and remedy: [Active orbitals localize on one fragment](https://reksstudio.github.io/learn/diagnose/index.md#diag-localized).

### Lowest roots of a large cassette: Davidson {#case-davidson}

**How are the lowest roots of a large cassette found without the dense matrix?**

* **Input:** input will be added

* **System:** system to be chosen

* **Output:** to be computed

* **Orbitals:** orbitals will be shown

* **Check:** the `SI Davidson solver` block and `Computed states k of r` ([SI Davidson solver](https://reksstudio.github.io/learn/reference/properties/index.md#si-davidson))

Why

Solvers, root count and convergence: [SI eigensolver](https://reksstudio.github.io/learn/concepts/index.md#si-solver).

## Linked files

[inputs/reks44_h4_cassettes.py](https://reksstudio.github.io/inputs/reks44_h4_cassettes.py.txt)

[inputs/reks44_h4_scan.py](https://reksstudio.github.io/inputs/reks44_h4_scan.py.txt)

[inputs/first_c2h4_90_basis.py](https://reksstudio.github.io/inputs/first_c2h4_90_basis.py.txt)

[inputs/reks44_h4_heisenberg.dat](https://reksstudio.github.io/inputs/reks44_h4_heisenberg.dat.txt)
