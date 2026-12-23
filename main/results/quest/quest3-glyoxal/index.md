# glyoxal — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-glyoxal/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# glyoxal

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![glyoxal: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_glyoxal.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* O

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: A<sub>u</sub> 2.88 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 3.012 | +0.132 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s1) | 2.529 | −0.351 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.452 | +0.572 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88) | **2.749** | **−0.131** | A<sub>u</sub> | n→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **2.868** | **−0.012** | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s1) | 3.590 | +0.710 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 3.159 | +0.279 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 2.482 | −0.398 | A<sub>u</sub> | n→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22) | **2.895** | **+0.015** | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 3.675 | +0.795 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 3.209 | +0.329 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s1) | 2.541 | −0.339 | A<sub>u</sub> | n→π<sup>\*</sup> |

### S2 {#s2}

TBE: B<sub>g</sub> 4.24 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 4.543 | +0.303 | B<sub>g</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s1) | 3.980 | −0.260 | B<sub>g</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 5.095 | +0.855 | B<sub>g</sub> | n→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88-s2) | **4.191** | **−0.049** | B<sub>g</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 4.592 | +0.352 | B<sub>g</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **4.007** | **−0.233** | B<sub>g</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s2) | 4.964 | +0.724 | B<sub>g</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 4.554 | +0.314 | B<sub>g</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 4.543 | +0.303 | B<sub>g</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s2) | 3.955 | −0.285 | B<sub>g</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 4.928 | +0.688 | B<sub>g</sub> | n→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88) | **4.227** | **−0.013** | B<sub>g</sub> | n→π<sup>\*</sup> |

### T1 {#t1}

TBE: A<sub>u</sub> 2.49 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **2.576** | **+0.086** | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s1) | 2.067 | −0.423 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 2.978 | +0.488 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 2.255 | −0.235 | A<sub>u</sub> | n→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22-t1) | **2.579** | **+0.089** | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s1) | 3.254 | +0.764 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 2.866 | +0.376 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 2.177 | −0.313 | A<sub>u</sub> | n→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22) | **2.475** | **−0.015** | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 3.188 | +0.698 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 2.757 | +0.267 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-t1) | 2.832 | +0.342 | A<sub>u</sub> | n→π<sup>\*</sup> |

### T2 {#t2}

TBE: B<sub>g</sub> 3.89 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 4.179 | +0.289 | B<sub>g</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **4.042** | **+0.152** | B<sub>g</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 4.642 | +0.752 | B<sub>g</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 3.699 | −0.192 | B<sub>g</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 4.260 | +0.370 | B<sub>g</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 3.571 | −0.319 | B<sub>g</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s2) | 4.577 | +0.687 | B<sub>g</sub> | n→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88) | **4.103** | **+0.213** | B<sub>g</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 4.173 | +0.283 | B<sub>g</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44-t2) | 4.265 | +0.375 | B<sub>g</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 4.484 | +0.594 | B<sub>g</sub> | n→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88-t2) | **4.016** | **+0.126** | B<sub>g</sub> | n→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; O coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, **T1**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_bh_22.py.txt)

(a, b)

![glyoxal, BH\&HLYP (2,2), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_22_16A.svg)**b** 16A · 0.0000\
−0.2471 · π

![glyoxal, BH\&HLYP (2,2), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_22_15A.svg)**a** 15A · 2.0000\
−0.3664 · σ

S2, T2

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_bh_22_S2.py.txt)

(a, b)

![glyoxal, BH\&HLYP (2,2), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_22_S2_16A.svg)**b** 16A · 0.0000\
−0.2484 · π

![glyoxal, BH\&HLYP (2,2), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_22_S2_14A.svg)**a** 14A · 2.0000\
−0.4437 · σ

### BH\&HLYP, (4,4)

S1, S2, T1

SA: PPS1, OSS1 (a→d); triplet configuration T_PPS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_bh_44_S1.py.txt)

(a, d)

![glyoxal, BH\&HLYP (4,4), S1 S2 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_44_S1_16A.svg)**d** 16A · 0.0000\
−0.2637 · π

![glyoxal, BH\&HLYP (4,4), S1 S2 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_44_S1_15A.svg)**a** 15A · 2.0000\
−0.3747 · σ

(b, c)

![glyoxal, BH\&HLYP (4,4), S1 S2 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_44_S1_17A.svg)**c** 17A · 0.0000\
−0.1340 · π

![glyoxal, BH\&HLYP (4,4), S1 S2 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_44_S1_14A.svg)**b** 14A · 2.0000\
−0.4184 · σ

**T2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_bh_44.py.txt)

(a, d)

![glyoxal, BH\&HLYP (4,4), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_44_16A.svg)**d** 16A · 0.0000\
−0.2173 · π

![glyoxal, BH\&HLYP (4,4), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_44_14A.svg)**a** 14A · 2.0000\
−0.4026 · σ

(b, c)

![glyoxal, BH\&HLYP (4,4), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_44_17A.svg)**c** 17A · 0.0000\
−0.2172 · π

![glyoxal, BH\&HLYP (4,4), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_44_15A.svg)**b** 15A · 2.0000\
−0.4026 · σ

### BH\&HLYP, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_bh_66.py.txt)

(a, f)

![glyoxal, BH\&HLYP (6,6), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_66_16A.svg)**f** 16A · 0.0000\
−0.3524 · π

![glyoxal, BH\&HLYP (6,6), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_66_15A.svg)**a** 15A · 2.0000\
−0.3895 · σ

(b, e)

![glyoxal, BH\&HLYP (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_66_17A.svg)**e** 17A · 0.0000\
−0.3107 · π

![glyoxal, BH\&HLYP (6,6), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_66_12A.svg)**b** 12A · 2.0000\
−0.5594 · π

(c, d)

![glyoxal, BH\&HLYP (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_66_18A.svg)**d** 18A · 0.0000\
−0.0698 · σ<sup>f</sup>

![glyoxal, BH\&HLYP (6,6), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_66_13A.svg)**c** 13A · 2.0000\
−0.5091 · π

S2, T2

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_bh_66_S2.py.txt)

(a, f)

![glyoxal, BH\&HLYP (6,6), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_66_S2_16A.svg)**f** 16A · 0.0000\
−0.3550 · π

![glyoxal, BH\&HLYP (6,6), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_66_S2_14A.svg)**a** 14A · 2.0000\
−0.4716 · σ

(b, e)

![glyoxal, BH\&HLYP (6,6), S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_66_S2_17A.svg)**e** 17A · 0.0000\
−0.3052 · π

![glyoxal, BH\&HLYP (6,6), S2 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_66_S2_12A.svg)**b** 12A · 2.0000\
−0.5625 · π

(c, d)

![glyoxal, BH\&HLYP (6,6), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_66_S2_18A.svg)**d** 18A · 0.0000\
−0.0729 · σ<sup>f</sup>

![glyoxal, BH\&HLYP (6,6), S2 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_66_S2_13A.svg)**c** 13A · 2.0000\
−0.5171 · π

### BH\&HLYP, (8,8)

**S1**, T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_bh_88.py.txt)

(a, h)

![glyoxal, BH\&HLYP (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_88_18A.svg)**h** 18A · 0.0000\
−0.1319 · σ

![glyoxal, BH\&HLYP (8,8), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_88_14A.svg)**a** 14A · 2.0000\
−0.4734 · σ

(b, g)

![glyoxal, BH\&HLYP (8,8), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_88_19A.svg)**g** 19A · 0.0000\
−0.1285 · σ<sup>f</sup>

![glyoxal, BH\&HLYP (8,8), S1 T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_88_11A.svg)**b** 11A · 2.0000\
−0.6202 · σ

(c, f)

![glyoxal, BH\&HLYP (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_88_17A.svg)**f** 17A · 0.0000\
−0.3809 · π

![glyoxal, BH\&HLYP (8,8), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_88_13A.svg)**c** 13A · 2.0000\
−0.5235 · π

(d, e)

![glyoxal, BH\&HLYP (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_88_16A.svg)**e** 16A · 0.0000\
−0.3826 · π

![glyoxal, BH\&HLYP (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_88_15A.svg)**d** 15A · 2.0000\
−0.4204 · σ

**S2**, T2

SA: PPS1, OSS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_bh_88_S2.py.txt)

(a, h)

![glyoxal, BH\&HLYP (8,8), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_88_S2_18A.svg)**h** 18A · 0.0000\
−0.1099 · σ<sup>f</sup>

![glyoxal, BH\&HLYP (8,8), S2 T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_88_S2_9A.svg)**a** 9A · 2.0000\
−0.6994 · σ

(b, g)

![glyoxal, BH\&HLYP (8,8), S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_88_S2_17A.svg)**g** 17A · 0.0000\
−0.3506 · π

![glyoxal, BH\&HLYP (8,8), S2 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_88_S2_13A.svg)**b** 13A · 2.0000\
−0.5235 · π

(c, f)

![glyoxal, BH\&HLYP (8,8), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_88_S2_16A.svg)**f** 16A · 0.0000\
−0.3690 · π

![glyoxal, BH\&HLYP (8,8), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_88_S2_14A.svg)**c** 14A · 2.0000\
−0.4920 · σ

(d, e)

![glyoxal, BH\&HLYP (8,8), S2 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_88_S2_20A.svg)**e** 20A · 0.0000\
0.0004 · σ<sup>f</sup>

![glyoxal, BH\&HLYP (8,8), S2 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/bh_88_S2_15A.svg)**d** 15A · 2.0000\
−0.3929 · σ

### M08-SO, (2,2)

**S1**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_m08_22.py.txt)

(a, b)

![glyoxal, M08-SO (2,2), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_22_16A.svg)**b** 16A · 0.0000\
−0.2509 · π

![glyoxal, M08-SO (2,2), S1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_22_15A.svg)**a** 15A · 2.0000\
−0.3676 · σ

S2, T2

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_m08_22_S2.py.txt)

(a, b)

![glyoxal, M08-SO (2,2), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_22_S2_16A.svg)**b** 16A · 0.0000\
−0.2563 · π

![glyoxal, M08-SO (2,2), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_22_S2_14A.svg)**a** 14A · 2.0000\
−0.4479 · σ

**T1**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_m08_22_T1.py.txt)

(a, b)

![glyoxal, M08-SO (2,2), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_22_T1_16A.svg)**b** 16A · 0.0000\
−0.2534 · π

![glyoxal, M08-SO (2,2), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_22_T1_15A.svg)**a** 15A · 2.0000\
−0.3705 · σ

### M08-SO, (4,4)

S1, T1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_m08_44_S1.py.txt)

(a, d)

![glyoxal, M08-SO (4,4), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_44_S1_17A.svg)**d** 17A · 0.0000\
−0.2226 · π

![glyoxal, M08-SO (4,4), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_44_S1_14A.svg)**a** 14A · 2.0000\
−0.4075 · σ

(b, c)

![glyoxal, M08-SO (4,4), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_44_S1_16A.svg)**c** 16A · 0.0000\
−0.2226 · π

![glyoxal, M08-SO (4,4), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_44_S1_15A.svg)**b** 15A · 2.0000\
−0.4075 · σ

**S2**, T2

SA: PPS1, OSS1 (a→d); triplet configuration T_PPS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_m08_44.py.txt)

(a, d)

![glyoxal, M08-SO (4,4), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_44_16A.svg)**d** 16A · 0.0000\
−0.2696 · π

![glyoxal, M08-SO (4,4), S2 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_44_15A.svg)**a** 15A · 2.0000\
−0.3775 · σ

(b, c)

![glyoxal, M08-SO (4,4), S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_44_17A.svg)**c** 17A · 0.0000\
−0.1451 · π

![glyoxal, M08-SO (4,4), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_44_14A.svg)**b** 14A · 2.0000\
−0.4263 · σ

### M08-SO, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_m08_66.py.txt)

(a, f)

![glyoxal, M08-SO (6,6), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_66_16A.svg)**f** 16A · 0.0000\
−0.3534 · π

![glyoxal, M08-SO (6,6), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_66_15A.svg)**a** 15A · 2.0000\
−0.3929 · σ

(b, e)

![glyoxal, M08-SO (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_66_17A.svg)**e** 17A · 0.0000\
−0.3120 · π

![glyoxal, M08-SO (6,6), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_66_12A.svg)**b** 12A · 2.0000\
−0.5673 · π

(c, d)

![glyoxal, M08-SO (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_66_18A.svg)**d** 18A · 0.0000\
−0.0791 · σ<sup>f</sup>

![glyoxal, M08-SO (6,6), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_66_13A.svg)**c** 13A · 2.0000\
−0.5178 · π

S2, T2

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_m08_66_S2.py.txt)

(a, f)

![glyoxal, M08-SO (6,6), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_66_S2_16A.svg)**f** 16A · 0.0000\
−0.3572 · π

![glyoxal, M08-SO (6,6), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_66_S2_14A.svg)**a** 14A · 2.0000\
−0.4744 · σ

(b, e)

![glyoxal, M08-SO (6,6), S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_66_S2_17A.svg)**e** 17A · 0.0000\
−0.3051 · π

![glyoxal, M08-SO (6,6), S2 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_66_S2_12A.svg)**b** 12A · 2.0000\
−0.5707 · π

(c, d)

![glyoxal, M08-SO (6,6), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_66_S2_18A.svg)**d** 18A · 0.0000\
−0.0829 · σ<sup>f</sup>

![glyoxal, M08-SO (6,6), S2 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_66_S2_13A.svg)**c** 13A · 2.0000\
−0.5247 · π

### M08-SO, (8,8)

S1, S2, T1, **T2**

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_m08_88.py.txt)

(a, h)

![glyoxal, M08-SO (8,8), S1 S2 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_88_19A.svg)**h** 19A · 0.0000\
−0.1351 · σ

![glyoxal, M08-SO (8,8), S1 S2 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_88_14A.svg)**a** 14A · 2.0000\
−0.4810 · σ

(b, g)

![glyoxal, M08-SO (8,8), S1 S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_88_18A.svg)**g** 18A · 0.0000\
−0.1381 · σ<sup>f</sup>

![glyoxal, M08-SO (8,8), S1 S2 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_88_11A.svg)**b** 11A · 2.0000\
−0.6205 · σ

(c, f)

![glyoxal, M08-SO (8,8), S1 S2 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_88_16A.svg)**f** 16A · 0.0000\
−0.3935 · π

![glyoxal, M08-SO (8,8), S1 S2 T1 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_88_13A.svg)**c** 13A · 2.0000\
−0.5331 · π

(d, e)

![glyoxal, M08-SO (8,8), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_88_17A.svg)**e** 17A · 0.0000\
−0.3899 · π

![glyoxal, M08-SO (8,8), S1 S2 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/m08_88_15A.svg)**d** 15A · 2.0000\
−0.4235 · σ

### ωB97X, (2,2)

**S1**, **T1**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_wb_22.py.txt)

(a, b)

![glyoxal, ωB97X (2,2), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_22_16A.svg)**b** 16A · 0.0000\
−0.2877 · π

![glyoxal, ωB97X (2,2), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_22_15A.svg)**a** 15A · 2.0000\
−0.3953 · σ

S2, T2

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_wb_22_S2.py.txt)

(a, b)

![glyoxal, ωB97X (2,2), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_22_S2_16A.svg)**b** 16A · 0.0000\
−0.2887 · π

![glyoxal, ωB97X (2,2), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_22_S2_14A.svg)**a** 14A · 2.0000\
−0.4685 · σ

### ωB97X, (4,4)

S1, T1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_wb_44.py.txt)

(a, d)

![glyoxal, ωB97X (4,4), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_44_17A.svg)**d** 17A · 0.0000\
−0.2524 · π

![glyoxal, ωB97X (4,4), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_44_14A.svg)**a** 14A · 2.0000\
−0.4306 · σ

(b, c)

![glyoxal, ωB97X (4,4), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_44_16A.svg)**c** 16A · 0.0000\
−0.2524 · π

![glyoxal, ωB97X (4,4), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_44_15A.svg)**b** 15A · 2.0000\
−0.4305 · σ

S2

SA: PPS1, OSS1 (a→d); triplet configuration T_PPS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_wb_44_S2.py.txt)

(a, d)

![glyoxal, ωB97X (4,4), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_44_S2_16A.svg)**d** 16A · 0.0000\
−0.3020 · π

![glyoxal, ωB97X (4,4), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_44_S2_15A.svg)**a** 15A · 2.0000\
−0.4027 · σ

(b, c)

![glyoxal, ωB97X (4,4), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_44_S2_17A.svg)**c** 17A · 0.0000\
−0.1742 · π

![glyoxal, ωB97X (4,4), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_44_S2_14A.svg)**b** 14A · 2.0000\
−0.4501 · σ

T2

SA: PPS1, OSS1 (a→d); triplet configuration T_PPS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_wb_44_T2.py.txt)

(a, d)

![glyoxal, ωB97X (4,4), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_44_T2_16A.svg)**d** 16A · 0.0000\
−0.3092 · π

![glyoxal, ωB97X (4,4), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_44_T2_14A.svg)**a** 14A · 2.0000\
−0.4737 · σ

(b, c)

![glyoxal, ωB97X (4,4), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_44_T2_17A.svg)**c** 17A · 0.0000\
−0.1962 · π

![glyoxal, ωB97X (4,4), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_44_T2_12A.svg)**b** 12A · 2.0000\
−0.5812 · π

### ωB97X, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_wb_66.py.txt)

(a, f)

![glyoxal, ωB97X (6,6), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_66_16A.svg)**f** 16A · 0.0000\
−0.3850 · π

![glyoxal, ωB97X (6,6), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_66_15A.svg)**a** 15A · 2.0000\
−0.4194 · σ

(b, e)

![glyoxal, ωB97X (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_66_17A.svg)**e** 17A · 0.0000\
−0.3444 · π

![glyoxal, ωB97X (6,6), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_66_12A.svg)**b** 12A · 2.0000\
−0.5993 · π

(c, d)

![glyoxal, ωB97X (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_66_18A.svg)**d** 18A · 0.0000\
−0.0889 · σ<sup>f</sup>

![glyoxal, ωB97X (6,6), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_66_13A.svg)**c** 13A · 2.0000\
−0.5450 · π

S2, T2

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_wb_66_S2.py.txt)

(a, f)

![glyoxal, ωB97X (6,6), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_66_S2_16A.svg)**f** 16A · 0.0000\
−0.3887 · π

![glyoxal, ωB97X (6,6), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_66_S2_14A.svg)**a** 14A · 2.0000\
−0.4970 · σ

(b, e)

![glyoxal, ωB97X (6,6), S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_66_S2_17A.svg)**e** 17A · 0.0000\
−0.3433 · π

![glyoxal, ωB97X (6,6), S2 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_66_S2_12A.svg)**b** 12A · 2.0000\
−0.6022 · π

(c, d)

![glyoxal, ωB97X (6,6), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_66_S2_18A.svg)**d** 18A · 0.0000\
−0.0936 · σ<sup>f</sup>

![glyoxal, ωB97X (6,6), S2 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_66_S2_13A.svg)**c** 13A · 2.0000\
−0.5523 · π

### ωB97X, (8,8)

S1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_wb_88_S1.py.txt)

(a, h)

![glyoxal, ωB97X (8,8), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_S1_18A.svg)**h** 18A · 0.0000\
−0.1741 · σ

![glyoxal, ωB97X (8,8), S1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_S1_14A.svg)**a** 14A · 2.0000\
−0.5096 · σ

(b, g)

![glyoxal, ωB97X (8,8), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_S1_19A.svg)**g** 19A · 0.0000\
−0.1669 · σ<sup>f</sup>

![glyoxal, ωB97X (8,8), S1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_S1_11A.svg)**b** 11A · 2.0000\
−0.6517 · σ

(c, f)

![glyoxal, ωB97X (8,8), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_S1_17A.svg)**f** 17A · 0.0000\
−0.4127 · π

![glyoxal, ωB97X (8,8), S1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_S1_13A.svg)**c** 13A · 2.0000\
−0.5581 · π

(d, e)

![glyoxal, ωB97X (8,8), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_S1_16A.svg)**e** 16A · 0.0000\
−0.4149 · π

![glyoxal, ωB97X (8,8), S1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_S1_15A.svg)**d** 15A · 2.0000\
−0.4450 · σ

**S2**

SA: PPS1, OSS3 (c→f); weights: PPS1 0.550, each other 0.225. [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_wb_88.py.txt)

(a, h)

![glyoxal, ωB97X (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_18A.svg)**h** 18A · 0.0000\
−0.1291 · σ<sup>f</sup>

![glyoxal, ωB97X (8,8), S2, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_8A.svg)**a** 8A · 2.0000\
−0.7125 · σ

(b, g)

![glyoxal, ωB97X (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_17A.svg)**g** 17A · 0.0000\
−0.3836 · π

![glyoxal, ωB97X (8,8), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_13A.svg)**b** 13A · 2.0000\
−0.5392 · π

(c, f)

![glyoxal, ωB97X (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_16A.svg)**f** 16A · 0.0000\
−0.4062 · π

![glyoxal, ωB97X (8,8), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_14A.svg)**c** 14A · 2.0000\
−0.4834 · σ

(d, e)

![glyoxal, ωB97X (8,8), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_19A.svg)**e** 19A · 0.0000\
−0.0347 · σ<sup>f</sup>

![glyoxal, ωB97X (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_15A.svg)**d** 15A · 2.0000\
−0.4198 · σ

T1

SA: PPS1, OSS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_wb_88_T1.py.txt)

(a, h)

![glyoxal, ωB97X (8,8), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_T1_18A.svg)**h** 18A · 0.0000\
−0.1285 · σ<sup>f</sup>

![glyoxal, ωB97X (8,8), T1, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_T1_8A.svg)**a** 8A · 2.0000\
−0.7234 · σ

(b, g)

![glyoxal, ωB97X (8,8), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_T1_17A.svg)**g** 17A · 0.0000\
−0.3803 · π

![glyoxal, ωB97X (8,8), T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_T1_13A.svg)**b** 13A · 2.0000\
−0.5578 · π

(c, f)

![glyoxal, ωB97X (8,8), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_T1_16A.svg)**f** 16A · 0.0000\
−0.4006 · π

![glyoxal, ωB97X (8,8), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_T1_14A.svg)**c** 14A · 2.0000\
−0.5134 · σ

(d, e)

![glyoxal, ωB97X (8,8), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_T1_19A.svg)**e** 19A · 0.0000\
−0.0334 · σ<sup>f</sup>

![glyoxal, ωB97X (8,8), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_T1_15A.svg)**d** 15A · 2.0000\
−0.4294 · σ

**T2**

SA: PPS1, OSS85 (a→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_wb_88_T2.py.txt)

(a, h)

![glyoxal, ωB97X (8,8), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_T2_19A.svg)**h** 19A · 0.0000\
−0.1171 · σ<sup>f</sup>

![glyoxal, ωB97X (8,8), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_T2_14A.svg)**a** 14A · 2.0000\
−0.5150 · σ

(b, g)

![glyoxal, ωB97X (8,8), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_T2_18A.svg)**g** 18A · 0.0000\
−0.1496 · σ<sup>f</sup>

![glyoxal, ωB97X (8,8), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_T2_15A.svg)**b** 15A · 2.0000\
−0.4271 · σ

(c, f)

![glyoxal, ωB97X (8,8), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_T2_17A.svg)**f** 17A · 0.0000\
−0.4135 · π

![glyoxal, ωB97X (8,8), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_T2_12A.svg)**c** 12A · 2.0000\
−0.6113 · π

(d, e)

![glyoxal, ωB97X (8,8), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_T2_16A.svg)**e** 16A · 0.0002\
−0.4223 · π

![glyoxal, ωB97X (8,8), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_glyoxal/wb_88_T2_13A.svg)**d** 13A · 1.9998\
−0.5620 · π

[← furan](https://reksstudio.github.io/main/results/quest/quest3-furan/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-glyoxal) · [imidazole →](https://reksstudio.github.io/main/results/quest/quest3-imidazole/index.md)

## Linked files

[inputs/quest/quest3_glyoxal_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_bh_22.py.txt)

[inputs/quest/quest3_glyoxal_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_bh_22_S2.py.txt)

[inputs/quest/quest3_glyoxal_bh_44_S1.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_bh_44_S1.py.txt)

[inputs/quest/quest3_glyoxal_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_bh_44.py.txt)

[inputs/quest/quest3_glyoxal_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_bh_66.py.txt)

[inputs/quest/quest3_glyoxal_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_bh_66_S2.py.txt)

[inputs/quest/quest3_glyoxal_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_bh_88.py.txt)

[inputs/quest/quest3_glyoxal_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_bh_88_S2.py.txt)

[inputs/quest/quest3_glyoxal_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_m08_22.py.txt)

[inputs/quest/quest3_glyoxal_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_m08_22_S2.py.txt)

[inputs/quest/quest3_glyoxal_m08_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_m08_22_T1.py.txt)

[inputs/quest/quest3_glyoxal_m08_44_S1.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_m08_44_S1.py.txt)

[inputs/quest/quest3_glyoxal_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_m08_44.py.txt)

[inputs/quest/quest3_glyoxal_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_m08_66.py.txt)

[inputs/quest/quest3_glyoxal_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_m08_66_S2.py.txt)

[inputs/quest/quest3_glyoxal_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_m08_88.py.txt)

[inputs/quest/quest3_glyoxal_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_wb_22.py.txt)

[inputs/quest/quest3_glyoxal_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_wb_22_S2.py.txt)

[inputs/quest/quest3_glyoxal_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_wb_44.py.txt)

[inputs/quest/quest3_glyoxal_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_wb_44_S2.py.txt)

[inputs/quest/quest3_glyoxal_wb_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_wb_44_T2.py.txt)

[inputs/quest/quest3_glyoxal_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_wb_66.py.txt)

[inputs/quest/quest3_glyoxal_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_wb_66_S2.py.txt)

[inputs/quest/quest3_glyoxal_wb_88_S1.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_wb_88_S1.py.txt)

[inputs/quest/quest3_glyoxal_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_wb_88.py.txt)

[inputs/quest/quest3_glyoxal_wb_88_T1.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_wb_88_T1.py.txt)

[inputs/quest/quest3_glyoxal_wb_88_T2.py](https://reksstudio.github.io/inputs/quest/quest3_glyoxal_wb_88_T2.py.txt)
