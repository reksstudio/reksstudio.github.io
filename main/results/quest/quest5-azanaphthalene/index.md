# azanaphthalene — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest5-azanaphthalene/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# azanaphthalene

QUEST5: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST5.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![azanaphthalene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_azanaphthalene.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>3g</sub> 3.14 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 3.608 | +0.468 | B<sub>3g</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s1) | 3.389 | +0.249 | B<sub>3g</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **3.321** | **+0.180** | B<sub>3g</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s1) | 3.714 | +0.574 | B<sub>3g</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s1) | 3.365 | +0.225 | B<sub>3g</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 3.147 | +0.007 | B<sub>3g</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **3.136** | **−0.004** | B<sub>3g</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s1) | 3.428 | +0.288 | B<sub>3g</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s1) | 3.451 | +0.311 | B<sub>3g</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 3.242 | +0.102 | B<sub>3g</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **3.187** | **+0.047** | B<sub>3g</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s1) | 3.509 | +0.369 | B<sub>3g</sub> | n→π<sup>\*</sup> |

### S2 {#s2}

TBE: B<sub>2u</sub> 4.28 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 4.732 | +0.452 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 4.694 | +0.414 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 4.914 | +0.634 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88) | **4.683** | **+0.403** | B<sub>2u</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 4.784 | +0.504 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s2) | 4.713 | +0.433 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s2) | 4.885 | +0.605 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88) | **4.699** | **+0.419** | B<sub>2u</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 5.026 | +0.746 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s2) | 5.009 | +0.729 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 5.224 | +0.944 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88) | **4.975** | **+0.695** | B<sub>2u</sub> | π→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>3g</sub> 2.82 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 3.411 | +0.591 | B<sub>3g</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s1) | 3.086 | +0.266 | B<sub>3g</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **3.018** | **+0.198** | B<sub>3g</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s1) | 3.502 | +0.682 | B<sub>3g</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s1) | 3.218 | +0.398 | B<sub>3g</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 2.897 | +0.077 | B<sub>3g</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66-t1) | **2.844** | **+0.024** | B<sub>3g</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s1) | 3.273 | +0.453 | B<sub>3g</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s1) | 3.263 | +0.443 | B<sub>3g</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 2.952 | +0.132 | B<sub>3g</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **2.898** | **+0.079** | B<sub>3g</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s1) | 3.310 | +0.490 | B<sub>3g</sub> | n→π<sup>\*</sup> |

### T2 {#t2}

TBE: B<sub>2u</sub> 3.67 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 3.455 | −0.215 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **3.670** | **+0.000** | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 3.966 | +0.296 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 3.800 | +0.130 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **3.610** | **−0.060** | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s2) | 3.816 | +0.146 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s2) | 4.085 | +0.415 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 3.908 | +0.238 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22) | **3.603** | **−0.067** | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s2) | 3.807 | +0.137 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 4.116 | +0.446 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 3.932 | +0.262 | B<sub>2u</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_bh_22.py.txt)

(a, b)

![azanaphthalene, BH\&HLYP (2,2), S1 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_22_35A.svg)**b** 35A · 0.0000\
−0.1898 · π

![azanaphthalene, BH\&HLYP (2,2), S1 T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_22_33A.svg)**a** 33A · 2.0000\
−0.3288 · σ<sup>f</sup>

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_bh_22_S2.py.txt)

(a, b)

![azanaphthalene, BH\&HLYP (2,2), S2 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_22_S2_35A.svg)**b** 35A · 0.0000\
−0.1688 · π

![azanaphthalene, BH\&HLYP (2,2), S2 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_22_S2_33A.svg)**a** 33A · 2.0000\
−0.3318 · π

### BH\&HLYP, (4,4)

S1, T1

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_bh_44_S1.py.txt)

(a, d)

![azanaphthalene, BH\&HLYP (4,4), S1 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_44_S1_36A.svg)**d** 36A · 0.0000\
−0.1584 · π

![azanaphthalene, BH\&HLYP (4,4), S1 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_44_S1_31A.svg)**a** 31A · 2.0000\
−0.3774 · σ

(b, c)

![azanaphthalene, BH\&HLYP (4,4), S1 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_44_S1_35A.svg)**c** 35A · 0.0000\
−0.2021 · π

![azanaphthalene, BH\&HLYP (4,4), S1 T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_44_S1_33A.svg)**b** 33A · 2.0000\
−0.3345 · σ<sup>f</sup>

S2, **T2**

SA: PPS1, OSS4 (b→d); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_bh_44.py.txt)

(a, d)

![azanaphthalene, BH\&HLYP (4,4), S2 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_44_35A.svg)**d** 35A · 0.0001\
−0.1836 · π

![azanaphthalene, BH\&HLYP (4,4), S2 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_44_32A.svg)**a** 32A · 1.9999\
−0.3656 · π

(b, c)

![azanaphthalene, BH\&HLYP (4,4), S2 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_44_36A.svg)**c** 36A · 0.0000\
−0.1519 · π

![azanaphthalene, BH\&HLYP (4,4), S2 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_44_33A.svg)**b** 33A · 2.0000\
−0.3424 · π

### BH\&HLYP, (6,6)

**S1**, **T1**

SA: PPS1, OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_bh_66.py.txt)

(a, f)

![azanaphthalene, BH\&HLYP (6,6), S1 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_66_36A.svg)**f** 36A · 0.0000\
−0.1833 · π

![azanaphthalene, BH\&HLYP (6,6), S1 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_66_31A.svg)**a** 31A · 2.0000\
−0.3801 · σ

(b, e)

![azanaphthalene, BH\&HLYP (6,6), S1 T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_66_37A.svg)**e** 37A · 0.0000\
−0.1145 · π

![azanaphthalene, BH\&HLYP (6,6), S1 T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_66_30A.svg)**b** 30A · 2.0000\
−0.4042 · σ

(c, d)

![azanaphthalene, BH\&HLYP (6,6), S1 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_66_35A.svg)**d** 35A · 0.0000\
−0.2074 · π

![azanaphthalene, BH\&HLYP (6,6), S1 T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_66_33A.svg)**c** 33A · 2.0000\
−0.3395 · σ<sup>f</sup>

S2, T2

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_bh_66_S2.py.txt)

(a, f)

![azanaphthalene, BH\&HLYP (6,6), S2 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_66_S2_37A.svg)**f** 37A · 0.0000\
−0.1164 · π

![azanaphthalene, BH\&HLYP (6,6), S2 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_66_S2_28A.svg)**a** 28A · 2.0000\
−0.4415 · π

(b, e)

![azanaphthalene, BH\&HLYP (6,6), S2 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_66_S2_35A.svg)**e** 35A · 0.0001\
−0.1747 · π

![azanaphthalene, BH\&HLYP (6,6), S2 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_66_S2_32A.svg)**b** 32A · 1.9999\
−0.3620 · π

(c, d)

![azanaphthalene, BH\&HLYP (6,6), S2 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_66_S2_36A.svg)**d** 36A · 0.0000\
−0.1234 · π

![azanaphthalene, BH\&HLYP (6,6), S2 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_66_S2_33A.svg)**c** 33A · 2.0000\
−0.3308 · π

### BH\&HLYP, (8,8)

S1, T1

SA: PPS1, OSS57 (a→f); triplet configuration T_PPS57 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_bh_88_S1.py.txt)

(a, h)

![azanaphthalene, BH\&HLYP (8,8), S1 T1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_88_S1_38A.svg)**h** 38A · 0.0000\
−0.0954 · π

![azanaphthalene, BH\&HLYP (8,8), S1 T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_88_S1_34A.svg)**a** 34A · 2.0000\
−0.3354 · σ<sup>f</sup>

(b, g)

![azanaphthalene, BH\&HLYP (8,8), S1 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_88_S1_35A.svg)**g** 35A · 0.0000\
−0.2296 · π

![azanaphthalene, BH\&HLYP (8,8), S1 T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_88_S1_28A.svg)**b** 28A · 2.0000\
−0.4565 · π

(c, f)

![azanaphthalene, BH\&HLYP (8,8), S1 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_88_S1_36A.svg)**f** 36A · 0.0001\
−0.2217 · π

![azanaphthalene, BH\&HLYP (8,8), S1 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_88_S1_31A.svg)**c** 31A · 1.9999\
−0.3777 · π

(d, e)

![azanaphthalene, BH\&HLYP (8,8), S1 T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_88_S1_37A.svg)**e** 37A · 0.0000\
−0.1970 · π

![azanaphthalene, BH\&HLYP (8,8), S1 T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_88_S1_33A.svg)**d** 33A · 2.0000\
−0.3403 · π

**S2**, T2

SA: PPS1, OSS8 (d→f); triplet configuration T_PPS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_bh_88.py.txt)

(a, h)

![azanaphthalene, BH\&HLYP (8,8), S2 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_88_38A.svg)**h** 38A · 0.0000\
−0.1146 · π

![azanaphthalene, BH\&HLYP (8,8), S2 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_88_27A.svg)**a** 27A · 2.0000\
−0.4690 · π

(b, g)

![azanaphthalene, BH\&HLYP (8,8), S2 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_88_35A.svg)**g** 35A · 0.0000\
−0.2236 · π

![azanaphthalene, BH\&HLYP (8,8), S2 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_88_28A.svg)**b** 28A · 2.0000\
−0.4516 · π

(c, f)

![azanaphthalene, BH\&HLYP (8,8), S2 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_88_36A.svg)**f** 36A · 0.0001\
−0.2098 · π

![azanaphthalene, BH\&HLYP (8,8), S2 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_88_32A.svg)**c** 32A · 1.9999\
−0.3727 · π

(d, e)

![azanaphthalene, BH\&HLYP (8,8), S2 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_88_37A.svg)**e** 37A · 0.0000\
−0.2048 · π

![azanaphthalene, BH\&HLYP (8,8), S2 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/bh_88_33A.svg)**d** 33A · 2.0000\
−0.3498 · π

### M08-SO, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_m08_22_S1.py.txt)

(a, b)

![azanaphthalene, M08-SO (2,2), S1 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_22_S1_35A.svg)**b** 35A · 0.0000\
−0.2016 · π

![azanaphthalene, M08-SO (2,2), S1 T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_22_S1_34A.svg)**a** 34A · 2.0000\
−0.3323 · σ<sup>f</sup>

S2, **T2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_m08_22.py.txt)

(a, b)

![azanaphthalene, M08-SO (2,2), S2 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_22_35A.svg)**b** 35A · 0.0000\
−0.1821 · π

![azanaphthalene, M08-SO (2,2), S2 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_22_33A.svg)**a** 33A · 2.0000\
−0.3469 · π

### M08-SO, (4,4)

S1, T1

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_m08_44.py.txt)

(a, d)

![azanaphthalene, M08-SO (4,4), S1 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_44_36A.svg)**d** 36A · 0.0000\
−0.1673 · π

![azanaphthalene, M08-SO (4,4), S1 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_44_31A.svg)**a** 31A · 2.0000\
−0.3812 · σ

(b, c)

![azanaphthalene, M08-SO (4,4), S1 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_44_35A.svg)**c** 35A · 0.0000\
−0.2127 · π

![azanaphthalene, M08-SO (4,4), S1 T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_44_34A.svg)**b** 34A · 2.0000\
−0.3369 · σ<sup>f</sup>

S2, T2

SA: PPS1, OSS4 (b→d); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_m08_44_S2.py.txt)

(a, d)

![azanaphthalene, M08-SO (4,4), S2 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_44_S2_35A.svg)**d** 35A · 0.0000\
−0.1955 · π

![azanaphthalene, M08-SO (4,4), S2 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_44_S2_32A.svg)**a** 32A · 2.0000\
−0.3800 · π

(b, c)

![azanaphthalene, M08-SO (4,4), S2 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_44_S2_36A.svg)**c** 36A · 0.0000\
−0.1632 · π

![azanaphthalene, M08-SO (4,4), S2 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_44_S2_33A.svg)**b** 33A · 2.0000\
−0.3560 · π

### M08-SO, (6,6)

**S1**

SA: PPS1, OSS1 (a→f), OSS2 (b→e), OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_m08_66.py.txt)

(a, f)

![azanaphthalene, M08-SO (6,6), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_66_36A.svg)**f** 36A · 0.0000\
−0.1526 · π

![azanaphthalene, M08-SO (6,6), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_66_32A.svg)**a** 32A · 2.0000\
−0.3843 · σ

(b, e)

![azanaphthalene, M08-SO (6,6), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_66_37A.svg)**e** 37A · 0.0000\
−0.1304 · π

![azanaphthalene, M08-SO (6,6), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_66_30A.svg)**b** 30A · 2.0000\
−0.4062 · σ

(c, d)

![azanaphthalene, M08-SO (6,6), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_66_35A.svg)**d** 35A · 0.0000\
−0.2171 · π

![azanaphthalene, M08-SO (6,6), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_66_34A.svg)**c** 34A · 2.0000\
−0.3339 · σ<sup>f</sup>

S2, T2

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_m08_66_S2.py.txt)

(a, f)

![azanaphthalene, M08-SO (6,6), S2 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_66_S2_37A.svg)**f** 37A · 0.0000\
−0.1341 · π

![azanaphthalene, M08-SO (6,6), S2 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_66_S2_28A.svg)**a** 28A · 2.0000\
−0.4568 · π

(b, e)

![azanaphthalene, M08-SO (6,6), S2 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_66_S2_35A.svg)**e** 35A · 0.0000\
−0.1919 · π

![azanaphthalene, M08-SO (6,6), S2 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_66_S2_32A.svg)**b** 32A · 2.0000\
−0.3771 · π

(c, d)

![azanaphthalene, M08-SO (6,6), S2 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_66_S2_36A.svg)**d** 36A · 0.0000\
−0.1439 · π

![azanaphthalene, M08-SO (6,6), S2 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_66_S2_33A.svg)**c** 33A · 2.0000\
−0.3476 · π

**T1**

SA: PPS1, OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_m08_66_T1.py.txt)

(a, f)

![azanaphthalene, M08-SO (6,6), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_66_T1_36A.svg)**f** 36A · 0.0000\
−0.1904 · π

![azanaphthalene, M08-SO (6,6), T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_66_T1_32A.svg)**a** 32A · 2.0000\
−0.3834 · σ

(b, e)

![azanaphthalene, M08-SO (6,6), T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_66_T1_37A.svg)**e** 37A · 0.0000\
−0.1288 · π

![azanaphthalene, M08-SO (6,6), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_66_T1_30A.svg)**b** 30A · 2.0000\
−0.4091 · σ

(c, d)

![azanaphthalene, M08-SO (6,6), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_66_T1_35A.svg)**d** 35A · 0.0000\
−0.2176 · π

![azanaphthalene, M08-SO (6,6), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_66_T1_34A.svg)**c** 34A · 2.0000\
−0.3412 · σ<sup>f</sup>

### M08-SO, (8,8)

S1, T1

SA: PPS1, OSS57 (a→f); triplet configuration T_PPS57 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_m08_88_S1.py.txt)

(a, h)

![azanaphthalene, M08-SO (8,8), S1 T1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_88_S1_38A.svg)**h** 38A · 0.0000\
−0.1051 · π

![azanaphthalene, M08-SO (8,8), S1 T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_88_S1_34A.svg)**a** 34A · 2.0000\
−0.3385 · σ<sup>f</sup>

(b, g)

![azanaphthalene, M08-SO (8,8), S1 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_88_S1_35A.svg)**g** 35A · 0.0000\
−0.2361 · π

![azanaphthalene, M08-SO (8,8), S1 T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_88_S1_28A.svg)**b** 28A · 2.0000\
−0.4690 · π

(c, f)

![azanaphthalene, M08-SO (8,8), S1 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_88_S1_36A.svg)**f** 36A · 0.0000\
−0.2313 · π

![azanaphthalene, M08-SO (8,8), S1 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_88_S1_31A.svg)**c** 31A · 2.0000\
−0.3906 · π

(d, e)

![azanaphthalene, M08-SO (8,8), S1 T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_88_S1_37A.svg)**e** 37A · 0.0000\
−0.2077 · π

![azanaphthalene, M08-SO (8,8), S1 T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_88_S1_33A.svg)**d** 33A · 2.0000\
−0.3551 · π

**S2**, T2

SA: PPS1, OSS8 (d→f); triplet configuration T_PPS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_m08_88.py.txt)

(a, h)

![azanaphthalene, M08-SO (8,8), S2 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_88_38A.svg)**h** 38A · 0.0000\
−0.1233 · π

![azanaphthalene, M08-SO (8,8), S2 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_88_27A.svg)**a** 27A · 2.0000\
−0.4826 · π

(b, g)

![azanaphthalene, M08-SO (8,8), S2 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_88_35A.svg)**g** 35A · 0.0000\
−0.2306 · π

![azanaphthalene, M08-SO (8,8), S2 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_88_28A.svg)**b** 28A · 2.0000\
−0.4651 · π

(c, f)

![azanaphthalene, M08-SO (8,8), S2 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_88_36A.svg)**f** 36A · 0.0000\
−0.2205 · π

![azanaphthalene, M08-SO (8,8), S2 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_88_31A.svg)**c** 31A · 2.0000\
−0.3865 · π

(d, e)

![azanaphthalene, M08-SO (8,8), S2 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_88_37A.svg)**e** 37A · 0.0000\
−0.2146 · π

![azanaphthalene, M08-SO (8,8), S2 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/m08_88_33A.svg)**d** 33A · 2.0000\
−0.3627 · π

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_wb_22_S1.py.txt)

(a, b)

![azanaphthalene, ωB97X (2,2), S1 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_22_S1_35A.svg)**b** 35A · 0.0000\
−0.2308 · π

![azanaphthalene, ωB97X (2,2), S1 T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_22_S1_34A.svg)**a** 34A · 2.0000\
−0.3631 · σ<sup>f</sup>

S2, **T2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_wb_22.py.txt)

(a, b)

![azanaphthalene, ωB97X (2,2), S2 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_22_35A.svg)**b** 35A · 0.0000\
−0.2064 · π

![azanaphthalene, ωB97X (2,2), S2 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_22_33A.svg)**a** 33A · 2.0000\
−0.3817 · π

### ωB97X, (4,4)

S1, T1

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_wb_44.py.txt)

(a, d)

![azanaphthalene, ωB97X (4,4), S1 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_44_36A.svg)**d** 36A · 0.0000\
−0.2005 · π

![azanaphthalene, ωB97X (4,4), S1 T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_44_32A.svg)**a** 32A · 2.0000\
−0.4112 · σ

(b, c)

![azanaphthalene, ωB97X (4,4), S1 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_44_35A.svg)**c** 35A · 0.0000\
−0.2435 · π

![azanaphthalene, ωB97X (4,4), S1 T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_44_34A.svg)**b** 34A · 2.0000\
−0.3681 · σ<sup>f</sup>

S2, T2

SA: PPS1, OSS4 (b→d); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_wb_44_S2.py.txt)

(a, d)

![azanaphthalene, ωB97X (4,4), S2 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_44_S2_35A.svg)**d** 35A · 0.0000\
−0.2217 · π

![azanaphthalene, ωB97X (4,4), S2 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_44_S2_31A.svg)**a** 31A · 2.0000\
−0.4136 · π

(b, c)

![azanaphthalene, ωB97X (4,4), S2 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_44_S2_36A.svg)**c** 36A · 0.0000\
−0.1943 · π

![azanaphthalene, ωB97X (4,4), S2 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_44_S2_33A.svg)**b** 33A · 2.0000\
−0.3923 · π

### ωB97X, (6,6)

**S1**, **T1**

SA: PPS1, OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_wb_66.py.txt)

(a, f)

![azanaphthalene, ωB97X (6,6), S1 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_66_36A.svg)**f** 36A · 0.0000\
−0.2215 · π

![azanaphthalene, ωB97X (6,6), S1 T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_66_32A.svg)**a** 32A · 2.0000\
−0.4143 · σ

(b, e)

![azanaphthalene, ωB97X (6,6), S1 T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_66_37A.svg)**e** 37A · 0.0000\
−0.1541 · π

![azanaphthalene, ωB97X (6,6), S1 T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_66_30A.svg)**b** 30A · 2.0000\
−0.4394 · σ

(c, d)

![azanaphthalene, ωB97X (6,6), S1 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_66_35A.svg)**d** 35A · 0.0000\
−0.2480 · π

![azanaphthalene, ωB97X (6,6), S1 T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_66_34A.svg)**c** 34A · 2.0000\
−0.3729 · σ<sup>f</sup>

S2, T2

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_wb_66_S2.py.txt)

(a, f)

![azanaphthalene, ωB97X (6,6), S2 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_66_S2_37A.svg)**f** 37A · 0.0000\
−0.1617 · π

![azanaphthalene, ωB97X (6,6), S2 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_66_S2_28A.svg)**a** 28A · 2.0000\
−0.4918 · π

(b, e)

![azanaphthalene, ωB97X (6,6), S2 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_66_S2_35A.svg)**e** 35A · 0.0000\
−0.2188 · π

![azanaphthalene, ωB97X (6,6), S2 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_66_S2_32A.svg)**b** 32A · 2.0000\
−0.4092 · π

(c, d)

![azanaphthalene, ωB97X (6,6), S2 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_66_S2_36A.svg)**d** 36A · 0.0000\
−0.1685 · π

![azanaphthalene, ωB97X (6,6), S2 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_66_S2_33A.svg)**c** 33A · 2.0000\
−0.3816 · π

### ωB97X, (8,8)

S1, T1

SA: PPS1, OSS57 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_wb_88_S1.py.txt)

(a, h)

![azanaphthalene, ωB97X (8,8), S1 T1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_88_S1_38A.svg)**h** 38A · 0.0000\
−0.1314 · π

![azanaphthalene, ωB97X (8,8), S1 T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_88_S1_34A.svg)**a** 34A · 2.0000\
−0.3681 · σ<sup>f</sup>

(b, g)

![azanaphthalene, ωB97X (8,8), S1 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_88_S1_36A.svg)**g** 36A · 0.0000\
−0.2659 · π

![azanaphthalene, ωB97X (8,8), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_88_S1_27A.svg)**b** 27A · 2.0000\
−0.5063 · π

(c, f)

![azanaphthalene, ωB97X (8,8), S1 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_88_S1_35A.svg)**f** 35A · 0.0000\
−0.2767 · π

![azanaphthalene, ωB97X (8,8), S1 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_88_S1_31A.svg)**c** 31A · 2.0000\
−0.4269 · π

(d, e)

![azanaphthalene, ωB97X (8,8), S1 T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_88_S1_37A.svg)**e** 37A · 0.0000\
−0.2442 · π

![azanaphthalene, ωB97X (8,8), S1 T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_88_S1_33A.svg)**d** 33A · 2.0000\
−0.3929 · π

**S2**, T2

SA: PPS1, OSS8 (d→f); triplet configuration T_PPS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_wb_88.py.txt)

(a, h)

![azanaphthalene, ωB97X (8,8), S2 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_88_38A.svg)**h** 38A · 0.0000\
−0.1517 · π

![azanaphthalene, ωB97X (8,8), S2 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_88_26A.svg)**a** 26A · 2.0000\
−0.5176 · π

(b, g)

![azanaphthalene, ωB97X (8,8), S2 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_88_35A.svg)**g** 35A · 0.0000\
−0.2614 · π

![azanaphthalene, ωB97X (8,8), S2 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_88_28A.svg)**b** 28A · 2.0000\
−0.4997 · π

(c, f)

![azanaphthalene, ωB97X (8,8), S2 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_88_37A.svg)**f** 37A · 0.0000\
−0.2484 · π

![azanaphthalene, ωB97X (8,8), S2 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_88_31A.svg)**c** 31A · 2.0000\
−0.4193 · π

(d, e)

![azanaphthalene, ωB97X (8,8), S2 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_88_36A.svg)**e** 36A · 0.0000\
−0.2509 · π

![azanaphthalene, ωB97X (8,8), S2 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_azanaphthalene/wb_88_33A.svg)**d** 33A · 2.0000\
−0.3982 · π

[← triazine](https://reksstudio.github.io/main/results/quest/quest3-triazine/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest5-azanaphthalene) · [benzoquinone →](https://reksstudio.github.io/main/results/quest/quest5-benzoquinone/index.md)

## Linked files

[inputs/quest/quest5_azanaphthalene_bh_22.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_bh_22.py.txt)

[inputs/quest/quest5_azanaphthalene_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_bh_22_S2.py.txt)

[inputs/quest/quest5_azanaphthalene_bh_44_S1.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_bh_44_S1.py.txt)

[inputs/quest/quest5_azanaphthalene_bh_44.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_bh_44.py.txt)

[inputs/quest/quest5_azanaphthalene_bh_66.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_bh_66.py.txt)

[inputs/quest/quest5_azanaphthalene_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_bh_66_S2.py.txt)

[inputs/quest/quest5_azanaphthalene_bh_88_S1.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_bh_88_S1.py.txt)

[inputs/quest/quest5_azanaphthalene_bh_88.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_bh_88.py.txt)

[inputs/quest/quest5_azanaphthalene_m08_22_S1.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_m08_22_S1.py.txt)

[inputs/quest/quest5_azanaphthalene_m08_22.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_m08_22.py.txt)

[inputs/quest/quest5_azanaphthalene_m08_44.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_m08_44.py.txt)

[inputs/quest/quest5_azanaphthalene_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_m08_44_S2.py.txt)

[inputs/quest/quest5_azanaphthalene_m08_66.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_m08_66.py.txt)

[inputs/quest/quest5_azanaphthalene_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_m08_66_S2.py.txt)

[inputs/quest/quest5_azanaphthalene_m08_66_T1.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_m08_66_T1.py.txt)

[inputs/quest/quest5_azanaphthalene_m08_88_S1.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_m08_88_S1.py.txt)

[inputs/quest/quest5_azanaphthalene_m08_88.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_m08_88.py.txt)

[inputs/quest/quest5_azanaphthalene_wb_22_S1.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_wb_22_S1.py.txt)

[inputs/quest/quest5_azanaphthalene_wb_22.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_wb_22.py.txt)

[inputs/quest/quest5_azanaphthalene_wb_44.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_wb_44.py.txt)

[inputs/quest/quest5_azanaphthalene_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_wb_44_S2.py.txt)

[inputs/quest/quest5_azanaphthalene_wb_66.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_wb_66.py.txt)

[inputs/quest/quest5_azanaphthalene_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_wb_66_S2.py.txt)

[inputs/quest/quest5_azanaphthalene_wb_88_S1.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_wb_88_S1.py.txt)

[inputs/quest/quest5_azanaphthalene_wb_88.py](https://reksstudio.github.io/inputs/quest/quest5_azanaphthalene_wb_88.py.txt)
