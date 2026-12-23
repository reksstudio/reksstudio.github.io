# Spin manifolds and J — REKS Studio Learn

HTML: <https://reksstudio.github.io/learn/branch/spin/>

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

[Learn](https://reksstudio.github.io/learn/index.md) › Spin manifolds and J

# Spin manifolds and J

## Spin manifolds and J {#branch-spin}

Every manifold of the catalog from one set of SA orbitals: [Spin manifold and run sector](https://reksstudio.github.io/learn/concepts/index.md#run-sector); input patterns and labels: [Spin manifolds (2S) and multi-manifold runs](https://reksstudio.github.io/learn/reference/index.md#spin-manifolds).

### Singlets and triplets of linear H₄ {#case-h4-singlet-triplet}

**How are the singlet and the triplet cassette set side by side?**

Input: [`reks44_h4_singlet_triplet.py`](https://reksstudio.github.io/inputs/reks44_h4_singlet_triplet.py.txt); charge 0, multiplicity 1; new file

Active space: catalog `reks44` = REKS(4,4); 2 pairs; 2S = 0 (18 configurations), 2 (11 configurations), 4 (1 configuration)

SA: [`sa_reks_extra`](https://reksstudio.github.io/learn/reference/options/index.md#row-sa_reks_extra) `[[1, 1, 1, 1, 0, 0, 0, 0]]`

SI: [`si_reks_configs`](https://reksstudio.github.io/learn/reference/options/index.md#row-si_reks_configs) `[[["full"]], [["full"]]]`

```python
"""SI-SA-REKS(4,4) of linear H4 (R = 1.6 A), BH&HLYP/6-31G: default SA pool + all-alpha determinant,
one full SI cassette per manifold (2S = 0, 2)."""
import psi4

psi4.set_output_file("reks44_h4_singlet_triplet.out", False)
psi4.set_memory("1 GB")

psi4.geometry("""
0 1
H 0.0 0.0 0.0
H 0.0 0.0 1.6
H 0.0 0.0 3.2
H 0.0 0.0 4.8
symmetry c1
""")

psi4.set_options({
    "basis": "6-31g",
    "reference": "reks",
    "reks": [4, 4],
    "reks_use_trah": True,
    "e_convergence": 1e-8,
    "d_convergence": 1e-6,
    "sa_reks_extra": [[1, 1, 1, 1, 0, 0, 0, 0]],
    "si_reks_configs": [[["full"]], [["full"]]],
})

e_sa, wfn = psi4.energy("bhhlyp", return_wfn=True)
print(f"E(SA) = {e_sa:.10f}")
print("S states:", wfn.array_variable("SSR TOTAL ENERGIES (IN CASSETTE 0)").np.ravel()[:3])
print("T states:", wfn.array_variable("SSR TOTAL ENERGIES (IN CASSETTE 1)").np.ravel()[:3])
print("J [Eh]  :", wfn.array_variable("SSR HEISENBERG J").np.ravel())
```

Look at: the two `Adiabatic states` blocks and `Spin-state energetics` ([Spin-state gaps and Heisenberg J](https://reksstudio.github.io/learn/reference/properties/index.md#spin-state-energetics))

Output: S0 -2.100629996034 E<sub>h</sub>; T1 -2.049090635182 E<sub>h</sub>; J = -5655.79 cm<sup>−1</sup>

Check: cassette 0 on 2S = 0, cassette 1 on 2S = 2, both from one SCF

Try: replace [`si_reks_configs`](https://reksstudio.github.io/learn/reference/options/index.md#row-si_reks_configs) by [`"si_reks_2spin": [2]`](https://reksstudio.github.io/learn/reference/options/index.md#row-si_reks_2spin): triplet states only; replace the three prints by `print("T states:", wfn.array_variable("SSR TOTAL ENERGIES").np.ravel()[:3])`: the triplet cassette is now cassette 0, and J needs both manifolds ([Input patterns](https://reksstudio.github.io/learn/reference/index.md#input-patterns))

```log
==> Spin-state energetics <==

    Spins  Low-spin state   High-spin state    E(low spin) [Eh]   E(high spin) [Eh]    Gap [eV]        J [Eh]   J [cm^-1]  Lowering(lo) [eV]  Lowering(hi) [eV]
    -----------------------------------------------------------------------------------------------------------------------------------------------------------
    S/T    S0 (cassette 0)  T1 (cassette 1)     -2.100629996034     -2.049090635182       1.402     -0.025770    -5655.79              0.902              1.113
    -----------------------------------------------------------------------------------------------------------------------------------------------------------
    Spins = the two spin multiplicities compared (S, D, T, Qa, Q, Sx, Sp by 2S = 0..6). Low-/high-spin state = lowest state of each multiplicity over all cassettes.
    Gap = E(high spin) - E(low spin). Lowering(lo/hi) = SI lowering of that state, min_i H_ii - E.
    J = -Gap/(2 S_high), for H = -2J S_A.S_B. J is a spin-coupling constant only if
    the two states have the same open-shell orbitals and similar SI lowering.
```

Why

Two SI groups without [`si_reks_2spin`](https://reksstudio.github.io/learn/reference/options/index.md#row-si_reks_2spin) take the ladder: group 0 → 2S = 0, group 1 → 2S = 2 ([Spin manifolds (2S) and multi-manifold runs](https://reksstudio.github.io/learn/reference/index.md#spin-manifolds)).

Branches from here: [Singlets, triplets and the quintet of linear H₄](#case-h4-heisenberg)

### Singlets, triplets and the quintet of linear H₄ {#case-h4-heisenberg}

**What does the quintet manifold add?**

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

Look at: `Spin-state energetics` ([Spin-state gaps and Heisenberg J](https://reksstudio.github.io/learn/reference/properties/index.md#spin-state-energetics))

Output: S0 -2.100621767999 E<sub>h</sub>; T1 -2.049091246110 E<sub>h</sub>; Q1 -1.889644028732 E<sub>h</sub>; J(T/Q) / J(S/T) = 1.55

Check: three cassettes; the quintet cassette holds one configuration, TT_SPS_0 ([Input patterns](https://reksstudio.github.io/learn/reference/index.md#input-patterns))

```log
==> Spin-state energetics <==

    Spins  Low-spin state   High-spin state    E(low spin) [Eh]   E(high spin) [Eh]    Gap [eV]        J [Eh]   J [cm^-1]  Lowering(lo) [eV]  Lowering(hi) [eV]
    -----------------------------------------------------------------------------------------------------------------------------------------------------------
    S/T    S0 (cassette 0)  T1 (cassette 1)     -2.100621767999     -2.049091246110       1.402     -0.025765    -5654.82              0.903              1.113
    T/Q    T1 (cassette 1)  Q1 (cassette 2)     -2.049091246110     -1.889644028732       4.339     -0.039862    -8748.65              1.113              0.000
    -----------------------------------------------------------------------------------------------------------------------------------------------------------
    J(T/Q) / J(S/T) = 1.55: ratio 1 = one J for all spin pairs (Lande interval rule).
```

Why

J is a coupling constant only for two states with the same open-shell orbitals ([Spin-state gaps and Heisenberg J](https://reksstudio.github.io/learn/reference/properties/index.md#spin-state-energetics)).

### Spin ladder of hexatriene, 2S = 0 to 6 {#case-hexatriene-ladder}

**Which states does one SCF of REKS(6,6) give on every manifold?**

Input: [`first_hexatriene.py`](https://reksstudio.github.io/inputs/first_hexatriene.py.txt), stage `reks`; charge 0, multiplicity 1

Active space: catalog `reks66` = REKS(6,6); 3 pairs; 2S = 0 (161 configurations), 2 (153 configurations), 4 (41 configurations), 6 (1 configuration)

SA: [`sa_reks_extra`](https://reksstudio.github.io/learn/reference/options/index.md#row-sa_reks_extra) `[[1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0]]`

SI: [`si_reks_configs`](https://reksstudio.github.io/learn/reference/options/index.md#row-si_reks_configs) `[[["full"]], [["full"]], [["full"]], [["full"]]]`; [`si_reks_2spin`](https://reksstudio.github.io/learn/reference/options/index.md#row-si_reks_2spin) `[0, 2, 4, 6]`

```python
"""SI-SA-REKS(6,6) of all-trans-hexatriene, BH&HLYP/6-31G(d), pi window from RKS orbitals; singlet, triplet,  # changed
quintet and septet states from one SCF.  # changed
python first_hexatriene.py rks   -> RKS orbitals: first_hexatriene_rks.wfn.npy + Molden file to inspect
python first_hexatriene.py reks  -> REKS(6,6) with pairs (pi1, pi6) (pi2, pi5) (pi3, pi4); LUMO+2 is sigma*"""  # changed
import sys

import psi4

stage = sys.argv[1]
psi4.set_output_file(f"first_hexatriene_{stage}.out", False)
psi4.set_memory("4 GB")  # changed

psi4.geometry("""
0 1
C  0.60339339  0.29949761 0.0  # changed
C -0.60339339 -0.29949761 0.0  # changed
C  1.86027300 -0.41756279 0.0  # changed
C -1.86027300  0.41756279 0.0  # changed
C  3.06217998  0.17861930 0.0  # changed
C -3.06217998 -0.17861930 0.0  # changed
H  0.65325904  1.38424312 0.0  # changed
H -0.65325904 -1.38424312 0.0  # changed
H  1.80329639 -1.50000213 0.0  # changed
H -1.80329639  1.50000213 0.0  # changed
H  3.14885369  1.25746431 0.0  # changed
H -3.14885369 -1.25746431 0.0  # changed
H  3.97661154 -0.39587705 0.0  # changed
H -3.97661154  0.39587705 0.0  # changed
symmetry c1
""")
psi4.set_options({"basis": "6-31g(d)", "scf_type": "pk"})

if stage == "rks":
    psi4.set_options({"molden_write": True})
    e, wfn = psi4.energy("bhhlyp", return_wfn=True)
    wfn.to_file("first_hexatriene_rks.wfn")
    print(f"E(RKS) = {e:.10f}")
else:
    psi4.set_options({
        "reference": "reks",
        "reks": [6, 6],  # changed
        "guess_active_window": ["HOMO-2", "HOMO-1", "HOMO", "LUMO", "LUMO+1", "LUMO+3"],  # changed
        "sa_reks_extra": [[1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0]],     # all-alpha determinant in SA  # changed
        "si_reks_configs": [[["full"]], [["full"]], [["full"]], [["full"]]],  # changed
        "si_reks_2spin": [0, 2, 4, 6],  # changed
        "si_reks_analysis": ["MULLIKEN_SPINS", "LOWDIN_SPINS"],      # + TRANSITION_DIPOLE, NO_OCCUPATIONS (always on)  # changed
    })
    e_sa, wfn = psi4.energy("bhhlyp", return_wfn=True, restart_file="first_hexatriene_rks.wfn.npy")
    print(f"E(SA) = {e_sa:.10f}")
```

Highlighted: changed from [Singlets, triplets and the quintet of butadiene](https://reksstudio.github.io/learn/path/p5/index.md#case-butadiene-spin); removed:

```python
"""SI-SA-REKS(4,4) of s-trans-butadiene, BH&HLYP/6-31G(d), pi window from RKS orbitals; SI on 2S = 0, 2, 4.
python first_butadiene_spin.py reks  -> REKS(4,4) with pairs (pi1, pi4) and (pi2, pi3)"""
psi4.set_memory("2 GB")
C
C 1 1.34
C 2 1.46 1 124.0
C 3 1.34 2 124.0 1 180.0
H 1 1.08 2 121.0 3 0.0
H 1 1.08 2 121.0 3 180.0
H 2 1.09 1 119.0 3 180.0
H 3 1.09 4 119.0 2 180.0
H 4 1.08 3 121.0 2 0.0
H 4 1.08 3 121.0 2 180.0
        "reks": [4, 4],
        "guess_active_window": ["HOMO-1", "HOMO", "LUMO", "LUMO+1"],
        "sa_reks_extra": [[1, 1, 1, 1, 0, 0, 0, 0]],                 # all-alpha determinant in SA, for SCF stability
        "si_reks_configs": [[["full"]], [["full"]], [["full"]]],
        "si_reks_2spin": [0, 2, 4],
    print("S states:", wfn.array_variable("SSR TOTAL ENERGIES (IN CASSETTE 0)").np.ravel()[:3])
    print("T states:", wfn.array_variable("SSR TOTAL ENERGIES (IN CASSETTE 1)").np.ravel()[:3])
    print("Q states:", wfn.array_variable("SSR TOTAL ENERGIES (IN CASSETTE 2)").np.ravel()[:3])
```

Look at: the `swaps` of the window, `State summary` and `Spin-state energetics`

Output: S0 -233.257194648118 E<sub>h</sub>; T1 -233.156667447891 E<sub>h</sub>; Q1 -232.953781053770 E<sub>h</sub>; Sp1 -232.680858028321 E<sub>h</sub>

Check: the window swaps LUMO+3 (π₆<sup>\*</sup>) into the active space; four cassettes, 2S = 0, 2, 4, 6

Try: `LUMO+2` in place of `LUMO+3`: the SCF converges as well, with a σ orbital in the active space ([Inspect the orbitals](https://reksstudio.github.io/learn/procedure/index.md#inspect-orbitals))

```log
GUESS READ: active window ['HOMO-2', 'HOMO-1', 'HOMO', 'LUMO', 'LUMO+1', 'LUMO+3'] -> MO columns [19, 20, 21, 22, 23, 24] (swaps [(24, 25)])
[...]
      Pairing scheme 0: (a,f) & (b,e) & (c,d) = (20A,25A) & (21A,24A) & (22A,23A)

      20A     -0.395991  (a)    n0_a =  1.999999    m0_a =  1.999999
      21A     -0.336589  (b)    n0_b =  1.999998    m0_b =  1.999997
      22A     -0.253880  (c)    n0_c =  1.999583    m0_c =  1.999498
      23A     -0.136213  (d)    n0_d =  0.000417    m0_d =  0.000502
      24A     -0.049277  (e)    n0_e =  0.000002    m0_e =  0.000003
      25A     -0.009472  (f)    n0_f =  0.000001    m0_f =  0.000001
```

```log
==> State summary [SUMMARY] <==

    State             E [Eh]  E-E(S0) [eV]  E-E(S0) [kcal/mol]  lambda [nm]    f_len   Main configurations (w_j in %)
    ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    S0     -233.257194648118         0.000                0.00            -        -   PPS1(16.0); PPS3(16.0); PPS2(15.9)
    T1     -233.156667447891         2.735               63.08            -        -   T_PPS3(42.0) 22A(c)->23A(d); T_PPS9(42.0) 22A(c)->23A(d); T_PPS2(4.7) 21A(b)->24A(e)
    T2     -233.108446955203         4.048               93.34            -        -   T_PPS5(26.2) 21A(b)->23A(d); T_PPS11(26.2) 21A(b)->23A(d); T_PPS6(20.6) 22A(c)->24A(e); T_PPS15(20.6) 22A(c)->24A(e)
    T3     -233.064381494834         5.247              120.99            -        -   T_PPS16(18.9) 20A(a)->23A(d); T_PPS13(18.9) 20A(a)->23A(d); T_PPS12(16.5) 22A(c)->25A(f)
    S1     -233.060479107503         5.353              123.44        231.6  1.54267   OSS3(47.8) 22A(c)->23A(d); OSS9(47.8) 22A(c)->23A(d); OSS12(1.0) 22A(c)->25A(f)
    S2     -233.051858873082         5.587              128.85        221.9  0.00000   DES3(17.5) 22A(c),22A(c)->23A(d),23A(d); DES9(17.5) 22A(c),22A(c)->23A(d),23A(d); OSS11(12.5) 21A(b)->23A(d)
    T4     -232.986282637365         7.372              170.00            -        -   T_PPS6(24.8) 22A(c)->24A(e); T_PPS15(24.8) 22A(c)->24A(e); T_PPS5(19.9) 21A(b)->23A(d)
    S3     -232.972262641086         7.753              178.80        159.9  0.00000   OSS6(24.6) 22A(c)->24A(e); OSS15(24.5) 22A(c)->24A(e); OSS5(23.1) 21A(b)->23A(d); OSS11(23.0) 21A(b)->23A(d)
    Q1     -232.953781053770         8.256              190.39            -        -   TT_PPS1(44.2) 21A(b)->24A(e), 22A(c)->23A(d); TT_PPS4(44.2) 21A(b)->23A(d), 22A(c)->24A(e); TT_PPS2(3.9) 20A(a)->25A(f), 22A(c)->23A(d)
[...]
    Sp1    -232.680858028321        15.683              361.66            -        -   TTT_SPS_0(100.0) 20A(a)->25A(f), 21A(b)->24A(e), 22A(c)->23A(d)
    ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    Printed states of the first cassette of each spin multiplicity, ordered by energy.
    lambda, f_len: - for a spin multiplicity other than S0's (no spin-orbit coupling).
    Main configurations: the 3 largest |w_j| >= 0.01 %, then every further |w_j| > 20 %.
```

```log
==> Spin-state energetics <==

    Spins  Low-spin state    High-spin state     E(low spin) [Eh]   E(high spin) [Eh]    Gap [eV]        J [Eh]   J [cm^-1]  Lowering(lo) [eV]  Lowering(hi) [eV]
    -------------------------------------------------------------------------------------------------------------------------------------------------------------
    S/T    S0 (cassette 0)   T1 (cassette 1)    -233.257194648118   -233.156667447891       2.735     -0.050264   -11031.59              0.522              1.116
    T/Q    T1 (cassette 1)   Q1 (cassette 2)    -233.156667447891   -232.953781053770       5.521     -0.050722   -11132.10              1.116              0.586
    Q/Sp   Q1 (cassette 2)   Sp1 (cassette 3)   -232.953781053770   -232.680858028321       7.427     -0.045487    -9983.28              0.586              0.000
    -------------------------------------------------------------------------------------------------------------------------------------------------------------
    J(T/Q) / J(S/T) = 1.01, J(Q/Sp) / J(S/T) = 0.90: ratio 1 = one J for all spin pairs (Lande interval rule).

    Spins = the two spin multiplicities compared (S, D, T, Qa, Q, Sx, Sp by 2S = 0..6). Low-/high-spin state = lowest state of each multiplicity over all cassettes.
    Gap = E(high spin) - E(low spin). Lowering(lo/hi) = SI lowering of that state, min_i H_ii - E.
    J = -Gap/(2 S_high), for H = -2J S_A.S_B. J is a spin-coupling constant only if
    the two states have the same open-shell orbitals and similar SI lowering.
```

Why

REKS(M,M) holds the manifolds 2S = 0, 2, …, M; a configuration of 2S = 2k carries k triplet geminals, prefixes T\_, TT\_, TTT\_ ([Spin manifold and run sector](https://reksstudio.github.io/learn/concepts/index.md#run-sector)).

Branches from here: [A triplet configuration in the SA ensemble](#case-hexatriene-sa-t1)

### A triplet configuration in the SA ensemble {#case-hexatriene-sa-t1}

**What changes when a triplet configuration enters the orbital optimization?**

Input: [`first_hexatriene_sa_t1.py`](https://reksstudio.github.io/inputs/first_hexatriene_sa_t1.py.txt), stage `reks`; charge 0, multiplicity 1

Active space: catalog `reks66` = REKS(6,6); 3 pairs; 2S = 0 (161 configurations), 2 (153 configurations), 4 (41 configurations), 6 (1 configuration)

SA: [`sa_reks_configs`](https://reksstudio.github.io/learn/reference/options/index.md#row-sa_reks_configs) `[["PPS1", "OSS1", "OSS2", "OSS3"], ["T_PPS3"]]`; [`sa_reks_2spin`](https://reksstudio.github.io/learn/reference/options/index.md#row-sa_reks_2spin) `[0, 2]`; [`sa_reks_extra`](https://reksstudio.github.io/learn/reference/options/index.md#row-sa_reks_extra) `[[1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0]]`

SI: [`si_reks_configs`](https://reksstudio.github.io/learn/reference/options/index.md#row-si_reks_configs) `[[["full"]], [["full"]], [["full"]], [["full"]]]`; [`si_reks_2spin`](https://reksstudio.github.io/learn/reference/options/index.md#row-si_reks_2spin) `[0, 2, 4, 6]`

```python
"""SI-SA-REKS(6,6) of all-trans-hexatriene, BH&HLYP/6-31G(d), pi window from RKS orbitals; T_PPS3 (main  # changed
configuration of T1) added to the SA ensemble on 2S = 2.  # changed
python first_hexatriene_sa_t1.py rks   -> RKS orbitals: first_hexatriene_sa_t1_rks.wfn.npy + Molden file to inspect
python first_hexatriene_sa_t1.py reks  -> REKS(6,6) with pairs (pi1, pi6) (pi2, pi5) (pi3, pi4); LUMO+2 is sigma*"""
import sys

import psi4

stage = sys.argv[1]
psi4.set_output_file(f"first_hexatriene_sa_t1_{stage}.out", False)
psi4.set_memory("4 GB")

psi4.geometry("""
0 1
C  0.60339339  0.29949761 0.0
C -0.60339339 -0.29949761 0.0
C  1.86027300 -0.41756279 0.0
C -1.86027300  0.41756279 0.0
C  3.06217998  0.17861930 0.0
C -3.06217998 -0.17861930 0.0
H  0.65325904  1.38424312 0.0
H -0.65325904 -1.38424312 0.0
H  1.80329639 -1.50000213 0.0
H -1.80329639  1.50000213 0.0
H  3.14885369  1.25746431 0.0
H -3.14885369 -1.25746431 0.0
H  3.97661154 -0.39587705 0.0
H -3.97661154  0.39587705 0.0
symmetry c1
""")
psi4.set_options({"basis": "6-31g(d)", "scf_type": "pk"})

if stage == "rks":
    psi4.set_options({"molden_write": True})
    e, wfn = psi4.energy("bhhlyp", return_wfn=True)
    wfn.to_file("first_hexatriene_sa_t1_rks.wfn")
    print(f"E(RKS) = {e:.10f}")
else:
    psi4.set_options({
        "reference": "reks",
        "reks": [6, 6],
        "guess_active_window": ["HOMO-2", "HOMO-1", "HOMO", "LUMO", "LUMO+1", "LUMO+3"],
        "sa_reks_extra": [[1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0]],     # all-alpha determinant in SA
        "sa_reks_configs": [["PPS1", "OSS1", "OSS2", "OSS3"], ["T_PPS3"]],  # changed
        "sa_reks_2spin": [0, 2],  # changed
        "si_reks_configs": [[["full"]], [["full"]], [["full"]], [["full"]]],
        "si_reks_2spin": [0, 2, 4, 6],
    })
    e_sa, wfn = psi4.energy("bhhlyp", return_wfn=True, restart_file="first_hexatriene_sa_t1_rks.wfn.npy")
    print(f"E(SA) = {e_sa:.10f}")
```

Highlighted: changed from [Spin ladder of hexatriene, 2S = 0 to 6](#case-hexatriene-ladder); removed:

```python
"""SI-SA-REKS(6,6) of all-trans-hexatriene, BH&HLYP/6-31G(d), pi window from RKS orbitals; singlet, triplet,
quintet and septet states from one SCF.
        "si_reks_analysis": ["MULLIKEN_SPINS", "LOWDIN_SPINS"],      # + TRANSITION_DIPOLE, NO_OCCUPATIONS (always on)
```

Look at: `SA pool` in the setup, then T1 and S0 in `State summary`

Output: S0 -233.256868143386 E<sub>h</sub>; T1 -233.160823026235 E<sub>h</sub>

Check: SA blocks on 2S = 0 and 2S = 2 in `SA pool`

```log
=> SA pool <=

    Cat  Config       SA weight  Definition
   -----------------------------------------------------------------------------
      0  PPS1          0.166667  A[(core) Phi_0(a,f) * Phi_0(b,e) * Phi_0(c,d)]
      6  OSS1          0.166667  A[(core) Phi_1(a,f) * Phi_0(b,e) * Phi_0(c,d)]
      7  OSS2          0.166667  A[(core) Phi_0(a,f) * Phi_1(b,e) * Phi_0(c,d)]
      8  OSS3          0.166667  A[(core) Phi_0(a,f) * Phi_0(b,e) * Phi_1(c,d)]
    163  T_PPS3        0.166667  A[(core) Phi_0(a,f) * Phi_0(b,e) * Phi_To(c,d)]
         Extra1        0.166667  A[(core) |a,b,c,d,e,f|]
   -----------------------------------------------------------------------------
                 sum = 1.000000
```

```log
==> State summary [SUMMARY] <==

    State             E [Eh]  E-E(S0) [eV]  E-E(S0) [kcal/mol]  lambda [nm]    f_len     Main configurations (w_j in %)
    -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    S0     -233.256868143386         0.000                0.00            -        -     PPS1(16.2); PPS3(16.1); PPS6(15.9)
    T1     -233.160823026235         2.614               60.27            -        -     T_PPS3(44.0) 22A(c)->23A(d); T_PPS9(44.0) 22A(c)->23A(d); T_PPS2(3.8) 21A(b)->24A(e)
[...]
    S1     -233.062151668759         5.299              122.19        234.0  1.45493     OSS3(48.5) 22A(c)->23A(d); OSS9(48.5) 22A(c)->23A(d); OSS2(0.5) 21A(b)->24A(e)
[...]
    -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    Printed states of the first cassette of each spin multiplicity, ordered by energy.
    lambda, f_len: - for a spin multiplicity other than S0's (no spin-orbit coupling).
    Main configurations: the 3 largest |w_j| >= 0.01 %, then every further |w_j| > 20 %.
```

Why

A configuration added to the SA ensemble enters the orbital optimization ([SA-REKS ensemble and weights](https://reksstudio.github.io/learn/concepts/index.md#sa-ensemble)); T_PPS3, with T_PPS9 of another pairing scheme, leads T1.

## Linked files

[inputs/reks44_h4_singlet_triplet.py](https://reksstudio.github.io/inputs/reks44_h4_singlet_triplet.py.txt)

[inputs/reks44_h4_heisenberg.dat](https://reksstudio.github.io/inputs/reks44_h4_heisenberg.dat.txt)

[inputs/first_hexatriene.py](https://reksstudio.github.io/inputs/first_hexatriene.py.txt)

[inputs/first_hexatriene_sa_t1.py](https://reksstudio.github.io/inputs/first_hexatriene_sa_t1.py.txt)
