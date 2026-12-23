# P5. Spin states — REKS Studio Learn

HTML: <https://reksstudio.github.io/learn/path/p5/>

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

[Learn](https://reksstudio.github.io/learn/index.md) › P5. Spin states

# P5. Spin states

The input of [P4. Two pairs](https://reksstudio.github.io/learn/path/p4/index.md#p4) with SI cassettes on 2S = 0, 2 and 4.

## Singlets, triplets and the quintet of butadiene {#case-butadiene-spin}

**Where is the triplet?**

Predict

One SCF, three spin manifolds. Which configurations hold the lowest triplet, and does it lie below S1?

Input: [`first_butadiene_spin.py`](https://reksstudio.github.io/inputs/first_butadiene_spin.py.txt), stage `reks`; charge 0, multiplicity 1

```python
"""SI-SA-REKS(4,4) of s-trans-butadiene, BH&HLYP/6-31G(d), pi window from RKS orbitals; SI on 2S = 0, 2, 4.  # changed
python first_butadiene_spin.py rks   -> RKS orbitals: first_butadiene_spin_rks.wfn.npy + Molden file to inspect
python first_butadiene_spin.py reks  -> REKS(4,4) with pairs (pi1, pi4) and (pi2, pi3)"""
import sys

import psi4

stage = sys.argv[1]
psi4.set_output_file(f"first_butadiene_spin_{stage}.out", False)
psi4.set_memory("2 GB")

psi4.geometry("""
0 1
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
symmetry c1
""")
psi4.set_options({"basis": "6-31g(d)", "scf_type": "pk"})

if stage == "rks":
    psi4.set_options({"molden_write": True})
    e, wfn = psi4.energy("bhhlyp", return_wfn=True)
    wfn.to_file("first_butadiene_spin_rks.wfn")
    print(f"E(RKS) = {e:.10f}")
else:
    psi4.set_options({
        "reference": "reks",
        "reks": [4, 4],
        "guess_active_window": ["HOMO-1", "HOMO", "LUMO", "LUMO+1"],
        "sa_reks_extra": [[1, 1, 1, 1, 0, 0, 0, 0]],                 # all-alpha determinant in SA, for SCF stability
        "si_reks_configs": [[["full"]], [["full"]], [["full"]]],  # changed
        "si_reks_2spin": [0, 2, 4],  # changed
    })
    e_sa, wfn = psi4.energy("bhhlyp", return_wfn=True, restart_file="first_butadiene_spin_rks.wfn.npy")
    print(f"E(SA) = {e_sa:.10f}")
    print("S states:", wfn.array_variable("SSR TOTAL ENERGIES (IN CASSETTE 0)").np.ravel()[:3])  # changed
    print("T states:", wfn.array_variable("SSR TOTAL ENERGIES (IN CASSETTE 1)").np.ravel()[:3])  # changed
    print("Q states:", wfn.array_variable("SSR TOTAL ENERGIES (IN CASSETTE 2)").np.ravel()[:3])  # changed
```

Highlighted: changed from [Two pairs: butadiene, REKS(4,4)](https://reksstudio.github.io/learn/path/p4/index.md#case-butadiene-44); removed:

```python
"""SI-SA-REKS(4,4) of s-trans-butadiene, BH&HLYP/6-31G(d), pi window from RKS orbitals.
    print("S states:", wfn.array_variable("SSR TOTAL ENERGIES").np.ravel()[:3])
```

Run settings

Active space: catalog `reks44` = REKS(4,4); 2 pairs; 2S = 0 (18 configurations), 2 (11 configurations), 4 (1 configuration)

SA: [`sa_reks_extra`](https://reksstudio.github.io/learn/reference/options/index.md#row-sa_reks_extra) `[[1, 1, 1, 1, 0, 0, 0, 0]]`

SI: [`si_reks_configs`](https://reksstudio.github.io/learn/reference/options/index.md#row-si_reks_configs) `[[["full"]], [["full"]], [["full"]]]`; [`si_reks_2spin`](https://reksstudio.github.io/learn/reference/options/index.md#row-si_reks_2spin) `[0, 2, 4]`

Look at: `State summary`, all printed roots by energy, and `Spin-state energetics` ([Spin-state gaps and Heisenberg J](https://reksstudio.github.io/learn/reference/properties/index.md#spin-state-energetics))

Output: S0 -155.891607685986 E<sub>h</sub>; T1 -155.771317685134 E<sub>h</sub>; S1 -155.660336272939 E<sub>h</sub>; Q1 -155.525107216965 E<sub>h</sub>

Check: one SCF; three cassettes, 2S = 0, 2, 4; roots labelled S, T, Q ([Adiabatic (SSR) states](https://reksstudio.github.io/learn/concepts/index.md#ssr-states))

Try: type [`si_reks_2spin`](https://reksstudio.github.io/learn/reference/options/index.md#row-si_reks_2spin) as `[2, 0, 4]`: the triplet block is printed first and the energies refer to T1, while the cassette index stays in ascending 2S ([Cassette order](https://reksstudio.github.io/learn/reference/index.md#cassette-order))

```log
==> State summary [SUMMARY] <==

    State             E [Eh]  E-E(S0) [eV]  E-E(S0) [kcal/mol]  lambda [nm]    f_len     Main configurations (w_j in %)
    -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    S0     -155.891607685986         0.000                0.00            -        -     PPS1(49.0); PPS2(48.7); DES2(0.7) 15A(b),15A(b)->16A(c),16A(c)
    T1     -155.771317685134         3.273               75.48            -        -     T_PPS2(91.4) 15A(b)->16A(c); T_PPS1(7.8) 14A(a)->17A(d); T_DES2(0.5) 14A(a)->17A(d), 15A(b),15A(b)->16A(c),16A(c)
[...]
    S1     -155.660336272939         6.293              145.13        197.0  1.17040     OSS2(99.5) 15A(b)->16A(c); OSS_DES1(0.2) 14A(a),14A(a)->17A(d),17A(d), 15A(b)->16A(c); OSS1(0.2) 14A(a)->17A(d)
[...]
    Q1     -155.525107216965         9.973              229.98            -        -     TT_SPS_0(100.0) 14A(a)->17A(d), 15A(b)->16A(c)
[...]
    -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    Printed states of the first cassette of each spin multiplicity, ordered by energy.
    lambda, f_len: - for a spin multiplicity other than S0's (no spin-orbit coupling).
    Main configurations: the 3 largest |w_j| >= 0.01 %, then every further |w_j| > 20 %.
```

```log
==> Spin-state energetics <==

    Spins  Low-spin state   High-spin state    E(low spin) [Eh]   E(high spin) [Eh]    Gap [eV]        J [Eh]   J [cm^-1]  Lowering(lo) [eV]  Lowering(hi) [eV]
    -----------------------------------------------------------------------------------------------------------------------------------------------------------
    S/T    S0 (cassette 0)  T1 (cassette 1)   -155.891607685986   -155.771317685134       3.273     -0.060145   -13200.30              0.272              0.613
    T/Q    T1 (cassette 1)  Q1 (cassette 2)   -155.771317685134   -155.525107216965       6.700     -0.061553   -13509.24              0.613              0.000
    -----------------------------------------------------------------------------------------------------------------------------------------------------------
    J(T/Q) / J(S/T) = 1.02: ratio 1 = one J for all spin pairs (Lande interval rule).
```

Why

A state of spin S > 0 needs no SCF of its own: it is a root of an SI cassette on manifold 2S, built in the converged SA orbitals ([Spin manifold and run sector](https://reksstudio.github.io/learn/concepts/index.md#run-sector)). REKS(4,4) holds 2S = 0, 2, 4; the states of each manifold are stored under its cassette, `SSR TOTAL ENERGIES (IN CASSETTE 1)` for the triplets ([SSR state energies](https://reksstudio.github.io/learn/reference/properties/index.md#ssr-energies)).

Next step: [P6. Forces](https://reksstudio.github.io/learn/path/p6/index.md#p6) — What are the forces on the atoms in a state?

Branches from here: [Singlets and triplets of linear H₄](https://reksstudio.github.io/learn/branch/spin/index.md#case-h4-singlet-triplet) · [Spin ladder of hexatriene, 2S = 0 to 6](https://reksstudio.github.io/learn/branch/spin/index.md#case-hexatriene-ladder)

## Linked files

[inputs/first_butadiene_spin.py](https://reksstudio.github.io/inputs/first_butadiene_spin.py.txt)
