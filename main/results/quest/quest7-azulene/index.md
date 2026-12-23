# azulene (QUEST7) — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest7-azulene/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# azulene

QUEST7: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST7.

[azulene in QUEST6](https://reksstudio.github.io/main/results/quest/quest6-azulene/index.md): S1 and S2.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![azulene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_azulene.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>2</sub> 2.161 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22-s1) | **2.331** | **+0.170** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s1) | 2.585 | +0.424 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 2.663 | +0.502 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 2.666 | +0.505 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **2.406** | **+0.245** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s1) | 2.611 | +0.450 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 2.689 | +0.528 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s1) | 2.804 | +0.643 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22-s1) | **2.313** | **+0.152** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s1) | 2.630 | +0.469 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 2.722 | +0.561 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 2.713 | +0.552 | B<sub>2</sub> | π→π<sup>\*</sup> |

### S2 {#s2}

TBE: A<sub>1</sub> 3.849 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 6.364 | +2.515 | A<sub>1</sub> | 2(π→π<sup>\*</sup>) |
| | [**(4,4)**](#bh-44-q7s2) | **3.811** | **−0.038** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.797 | −0.052 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 3.798 | −0.051 | A<sub>1</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 6.305 | +2.456 | A<sub>1</sub> | 2(π→π<sup>\*</sup>) |
| | [**(4,4)**](#m08-44) | **3.650** | **−0.200** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 3.598 | −0.251 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 3.624 | −0.225 | A<sub>1</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s1) | 6.513 | +2.664 | A<sub>1</sub> | 2(π→π<sup>\*</sup>) |
| | [**(4,4)**](#wb-44) | **3.911** | **+0.062** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.000 | +0.151 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 3.913 | +0.064 | A<sub>1</sub> | π→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>2</sub> 2.18 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t1) | 1.948 | −0.232 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44-t1) | **2.234** | **+0.054** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 2.433 | +0.253 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 2.460 | +0.280 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t1) | 2.035 | −0.145 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44-t1) | **2.293** | **+0.113** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 2.475 | +0.295 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s1) | 2.616 | +0.436 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t1) | 1.951 | −0.229 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-t1) | **2.265** | **+0.085** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 2.497 | +0.317 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 2.505 | +0.325 | B<sub>2</sub> | π→π<sup>\*</sup> |

### T2 {#t2}

TBE: A<sub>1</sub> 2.46 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22-t2) | **2.658** | **+0.198** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-t2) | 2.798 | +0.338 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 2.893 | +0.433 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 2.878 | +0.418 | A<sub>1</sub> | π→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22-t2) | **2.782** | **+0.322** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s1) | 2.913 | +0.453 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 2.983 | +0.523 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s1) | 2.972 | +0.512 | A<sub>1</sub> | π→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22-t2) | **2.700** | **+0.240** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-t2) | 2.836 | +0.376 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 2.970 | +0.510 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 2.899 | +0.439 | A<sub>1</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

**S1**, S2

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_22_S1.py.txt)

(a, b)

![azulene, BH\&HLYP (2,2), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_22_S1_35A.svg)**b** 35A · 0.0000\
−0.1457 · π

![azulene, BH\&HLYP (2,2), S1 S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_22_S1_34A.svg)**a** 34A · 2.0000\
−0.2468 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_22_T1.py.txt)

(a, b)

![azulene, BH\&HLYP (2,2), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_22_T1_35A.svg)**b** 35A · 0.0000\
−0.1417 · π

![azulene, BH\&HLYP (2,2), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_22_T1_34A.svg)**a** 34A · 2.0000\
−0.2422 · π

**T2**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_22_T2.py.txt)

(a, b)

![azulene, BH\&HLYP (2,2), T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_22_T2_35A.svg)**b** 35A · 0.0005\
−0.1090 · π

![azulene, BH\&HLYP (2,2), T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_22_T2_34A.svg)**a** 34A · 1.9995\
−0.2448 · π

### BH\&HLYP, (4,4)

S1

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_44_S1.py.txt)

(a, d)

![azulene, BH\&HLYP (4,4), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_44_S1_35A.svg)**d** 35A · 0.0004\
−0.1400 · π

![azulene, BH\&HLYP (4,4), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_44_S1_33A.svg)**a** 33A · 1.9996\
−0.2803 · π

(b, c)

![azulene, BH\&HLYP (4,4), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_44_S1_36A.svg)**c** 36A · 0.0003\
−0.1024 · π

![azulene, BH\&HLYP (4,4), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_44_S1_34A.svg)**b** 34A · 1.9997\
−0.2442 · π

**S2**

SA: PPS1, OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_44_Q7S2.py.txt)

(a, d)

![azulene, BH\&HLYP (4,4), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_44_Q7S2_35A.svg)**d** 35A · 0.0008\
−0.1512 · π

![azulene, BH\&HLYP (4,4), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_44_Q7S2_33A.svg)**a** 33A · 1.9992\
−0.2879 · π

(b, c)

![azulene, BH\&HLYP (4,4), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_44_Q7S2_36A.svg)**c** 36A · 0.0010\
−0.1388 · π

![azulene, BH\&HLYP (4,4), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_44_Q7S2_34A.svg)**b** 34A · 1.9990\
−0.2489 · π

**T1**

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_44_T1.py.txt)

(a, d)

![azulene, BH\&HLYP (4,4), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_44_T1_36A.svg)**d** 36A · 0.0000\
−0.1371 · π

![azulene, BH\&HLYP (4,4), T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_44_T1_33A.svg)**a** 33A · 2.0000\
−0.2854 · π

(b, c)

![azulene, BH\&HLYP (4,4), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_44_T1_35A.svg)**c** 35A · 0.0000\
−0.1514 · π

![azulene, BH\&HLYP (4,4), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_44_T1_34A.svg)**b** 34A · 2.0000\
−0.2520 · π

T2

SA: PPS1, OSS4 (b→d); triplet configurations T_PPS2 (b→c), T_PPS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_44_T2.py.txt)

(a, d)

![azulene, BH\&HLYP (4,4), T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_44_T2_35A.svg)**d** 35A · 0.0008\
−0.1562 · π

![azulene, BH\&HLYP (4,4), T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_44_T2_33A.svg)**a** 33A · 1.9992\
−0.2881 · π

(b, c)

![azulene, BH\&HLYP (4,4), T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_44_T2_36A.svg)**c** 36A · 0.0009\
−0.1336 · π

![azulene, BH\&HLYP (4,4), T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_44_T2_34A.svg)**b** 34A · 1.9991\
−0.2494 · π

### BH\&HLYP, (6,6)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_66.py.txt)

(a, f)

![azulene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_66_37A.svg)**f** 37A · 0.0000\
−0.0348 · π<sup>f</sup>

![azulene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_66_32A.svg)**a** 32A · 2.0000\
−0.3641 · π

(b, e)

![azulene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_66_35A.svg)**e** 35A · 0.0004\
−0.1454 · π

![azulene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_66_33A.svg)**b** 33A · 1.9996\
−0.2935 · π

(c, d)

![azulene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_66_36A.svg)**d** 36A · 0.0005\
−0.1387 · π

![azulene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_66_34A.svg)**c** 34A · 1.9995\
−0.2550 · π

### BH\&HLYP, (8,8)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_88.py.txt)

(a, h)

![azulene, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_88_37A.svg)**h** 37A · 0.0000\
−0.0341 · π

![azulene, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_88_33A.svg)**a** 33A · 2.0000\
−0.2957 · π

(b, g)

![azulene, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_88_38A.svg)**g** 38A · 0.0000\
−0.0233 · π<sup>f</sup>

![azulene, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_88_32A.svg)**b** 32A · 2.0000\
−0.3697 · π

(c, f)

![azulene, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_88_36A.svg)**f** 36A · 0.0000\
−0.1501 · π

![azulene, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_88_31A.svg)**c** 31A · 2.0000\
−0.4074 · π

(d, e)

![azulene, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_88_35A.svg)**e** 35A · 0.0005\
−0.1718 · π

![azulene, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_88_34A.svg)**d** 34A · 1.9995\
−0.2569 · π

### M08-SO, (2,2)

**S1**, S2

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_22.py.txt)

(a, b)

![azulene, M08-SO (2,2), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_22_35A.svg)**b** 35A · 0.0000\
−0.1608 · π

![azulene, M08-SO (2,2), S1 S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_22_34A.svg)**a** 34A · 2.0000\
−0.2617 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_22_T1.py.txt)

(a, b)

![azulene, M08-SO (2,2), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_22_T1_35A.svg)**b** 35A · 0.0000\
−0.1569 · π

![azulene, M08-SO (2,2), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_22_T1_34A.svg)**a** 34A · 2.0000\
−0.2576 · π

**T2**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_22_T2.py.txt)

(a, b)

![azulene, M08-SO (2,2), T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_22_T2_35A.svg)**b** 35A · 0.0002\
−0.1265 · π

![azulene, M08-SO (2,2), T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_22_T2_34A.svg)**a** 34A · 1.9998\
−0.2601 · π

### M08-SO, (4,4)

S1, T2

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_44_S1.py.txt)

(a, d)

![azulene, M08-SO (4,4), S1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_44_S1_35A.svg)**d** 35A · 0.0001\
−0.1569 · π

![azulene, M08-SO (4,4), S1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_44_S1_33A.svg)**a** 33A · 1.9999\
−0.2977 · π

(b, c)

![azulene, M08-SO (4,4), S1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_44_S1_36A.svg)**c** 36A · 0.0001\
−0.1212 · π

![azulene, M08-SO (4,4), S1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_44_S1_34A.svg)**b** 34A · 1.9999\
−0.2602 · π

**S2**

SA: PPS1, OSS1 (a→d); triplet configuration T_PPS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_44.py.txt)

(a, d)

![azulene, M08-SO (4,4), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_44_36A.svg)**d** 36A · 0.0000\
−0.1304 · π

![azulene, M08-SO (4,4), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_44_33A.svg)**a** 33A · 2.0000\
−0.3051 · π

(b, c)

![azulene, M08-SO (4,4), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_44_35A.svg)**c** 35A · 0.0000\
−0.1801 · π

![azulene, M08-SO (4,4), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_44_34A.svg)**b** 34A · 2.0000\
−0.2622 · π

**T1**

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_44_T1.py.txt)

(a, d)

![azulene, M08-SO (4,4), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_44_T1_36A.svg)**d** 36A · 0.0000\
−0.1506 · π

![azulene, M08-SO (4,4), T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_44_T1_33A.svg)**a** 33A · 2.0000\
−0.3018 · π

(b, c)

![azulene, M08-SO (4,4), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_44_T1_35A.svg)**c** 35A · 0.0000\
−0.1662 · π

![azulene, M08-SO (4,4), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_44_T1_34A.svg)**b** 34A · 2.0000\
−0.2664 · π

### M08-SO, (6,6)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_66.py.txt)

(a, f)

![azulene, M08-SO (6,6), S1 S2 T1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_66_37A.svg)**f** 37A · 0.0000\
−0.0558 · π<sup>f</sup>

![azulene, M08-SO (6,6), S1 S2 T1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_66_32A.svg)**a** 32A · 2.0000\
−0.3804 · π

(b, e)

![azulene, M08-SO (6,6), S1 S2 T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_66_35A.svg)**e** 35A · 0.0001\
−0.1625 · π

![azulene, M08-SO (6,6), S1 S2 T1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_66_33A.svg)**b** 33A · 1.9999\
−0.3128 · π

(c, d)

![azulene, M08-SO (6,6), S1 S2 T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_66_36A.svg)**d** 36A · 0.0001\
−0.1579 · π

![azulene, M08-SO (6,6), S1 S2 T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_66_34A.svg)**c** 34A · 1.9999\
−0.2737 · π

### M08-SO, (8,8)

S1, T1, T2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_88_S1.py.txt)

(a, h)

![azulene, M08-SO (8,8), S1 T1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_88_S1_37A.svg)**h** 37A · 0.0000\
−0.0524 · π

![azulene, M08-SO (8,8), S1 T1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_88_S1_33A.svg)**a** 33A · 2.0000\
−0.3075 · π

(b, g)

![azulene, M08-SO (8,8), S1 T1 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_88_S1_38A.svg)**g** 38A · 0.0000\
−0.0473 · π

![azulene, M08-SO (8,8), S1 T1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_88_S1_32A.svg)**b** 32A · 2.0000\
−0.3824 · π

(c, f)

![azulene, M08-SO (8,8), S1 T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_88_S1_36A.svg)**f** 36A · 0.0000\
−0.1658 · π

![azulene, M08-SO (8,8), S1 T1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_88_S1_31A.svg)**c** 31A · 2.0000\
−0.4208 · π

(d, e)

![azulene, M08-SO (8,8), S1 T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_88_S1_35A.svg)**e** 35A · 0.0001\
−0.1792 · π

![azulene, M08-SO (8,8), S1 T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_88_S1_34A.svg)**d** 34A · 1.9999\
−0.2690 · π

S2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS4 (d→e), T_PPS3 (c→f), T_PPS57 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_88.py.txt)

(a, h)

![azulene, M08-SO (8,8), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_88_38A.svg)**h** 38A · 0.0000\
−0.0408 · π

![azulene, M08-SO (8,8), S2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_88_31A.svg)**a** 31A · 2.0000\
−0.3885 · π

(b, g)

![azulene, M08-SO (8,8), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_88_37A.svg)**g** 37A · 0.0000\
−0.0518 · π<sup>f</sup>

![azulene, M08-SO (8,8), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_88_32A.svg)**b** 32A · 2.0000\
−0.3770 · π

(c, f)

![azulene, M08-SO (8,8), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_88_35A.svg)**f** 35A · 0.0000\
−0.1701 · π

![azulene, M08-SO (8,8), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_88_33A.svg)**c** 33A · 2.0000\
−0.3339 · π

(d, e)

![azulene, M08-SO (8,8), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_88_36A.svg)**e** 36A · 0.0001\
−0.1671 · π

![azulene, M08-SO (8,8), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_88_34A.svg)**d** 34A · 1.9999\
−0.2661 · π

### ωB97X, (2,2)

**S1**, S2

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_22_S1.py.txt)

(a, b)

![azulene, ωB97X (2,2), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_22_S1_35A.svg)**b** 35A · 0.0000\
−0.1915 · π

![azulene, ωB97X (2,2), S1 S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_22_S1_34A.svg)**a** 34A · 2.0000\
−0.2942 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_22_T1.py.txt)

(a, b)

![azulene, ωB97X (2,2), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_22_T1_35A.svg)**b** 35A · 0.0000\
−0.1874 · π

![azulene, ωB97X (2,2), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_22_T1_34A.svg)**a** 34A · 2.0000\
−0.2895 · π

**T2**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_22_T2.py.txt)

(a, b)

![azulene, ωB97X (2,2), T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_22_T2_35A.svg)**b** 35A · 0.0005\
−0.1523 · π

![azulene, ωB97X (2,2), T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_22_T2_34A.svg)**a** 34A · 1.9995\
−0.2920 · π

### ωB97X, (4,4)

S1

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_44_S1.py.txt)

(a, d)

![azulene, ωB97X (4,4), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_44_S1_35A.svg)**d** 35A · 0.0005\
−0.1847 · π

![azulene, ωB97X (4,4), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_44_S1_33A.svg)**a** 33A · 1.9995\
−0.3300 · π

(b, c)

![azulene, ωB97X (4,4), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_44_S1_36A.svg)**c** 36A · 0.0003\
−0.1440 · π

![azulene, ωB97X (4,4), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_44_S1_34A.svg)**b** 34A · 1.9996\
−0.2921 · π

**S2**

SA: PPS1, OSS3 (a→c), OSS4 (b→d); triplet configurations T_PPS3 (a→c), T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_44.py.txt)

(a, d)

![azulene, ωB97X (4,4), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_44_35A.svg)**d** 35A · 0.0009\
−0.1914 · π

![azulene, ωB97X (4,4), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_44_33A.svg)**a** 33A · 1.9991\
−0.3324 · π

(b, c)

![azulene, ωB97X (4,4), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_44_36A.svg)**c** 36A · 0.0008\
−0.1566 · π

![azulene, ωB97X (4,4), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_44_34A.svg)**b** 34A · 1.9992\
−0.2939 · π

**T1**

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_44_T1.py.txt)

(a, d)

![azulene, ωB97X (4,4), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_44_T1_36A.svg)**d** 36A · 0.0000\
−0.1799 · π

![azulene, ωB97X (4,4), T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_44_T1_33A.svg)**a** 33A · 2.0000\
−0.3354 · π

(b, c)

![azulene, ωB97X (4,4), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_44_T1_35A.svg)**c** 35A · 0.0000\
−0.1966 · π

![azulene, ωB97X (4,4), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_44_T1_34A.svg)**b** 34A · 2.0000\
−0.2997 · π

T2

SA: PPS1, OSS4 (b→d); triplet configurations T_PPS2 (b→c), T_PPS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_44_T2.py.txt)

(a, d)

![azulene, ωB97X (4,4), T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_44_T2_35A.svg)**d** 35A · 0.0011\
−0.2013 · π

![azulene, ωB97X (4,4), T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_44_T2_33A.svg)**a** 33A · 1.9989\
−0.3377 · π

(b, c)

![azulene, ωB97X (4,4), T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_44_T2_36A.svg)**c** 36A · 0.0013\
−0.1775 · π

![azulene, ωB97X (4,4), T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_44_T2_34A.svg)**b** 34A · 1.9987\
−0.2973 · π

### ωB97X, (6,6)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_66.py.txt)

(a, f)

![azulene, ωB97X (6,6), S1 S2 T1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_66_37A.svg)**f** 37A · 0.0000\
−0.0539 · π<sup>f</sup>

![azulene, ωB97X (6,6), S1 S2 T1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_66_32A.svg)**a** 32A · 2.0000\
−0.4152 · π

(b, e)

![azulene, ωB97X (6,6), S1 S2 T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_66_35A.svg)**e** 35A · 0.0005\
−0.1892 · π

![azulene, ωB97X (6,6), S1 S2 T1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_66_33A.svg)**b** 33A · 1.9995\
−0.3408 · π

(c, d)

![azulene, ωB97X (6,6), S1 S2 T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_66_36A.svg)**d** 36A · 0.0006\
−0.1785 · π

![azulene, ωB97X (6,6), S1 S2 T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_66_34A.svg)**c** 34A · 1.9994\
−0.2997 · π

### ωB97X, (8,8)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_88.py.txt)

(a, h)

![azulene, ωB97X (8,8), S1 S2 T1 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_88_38A.svg)**h** 38A · 0.0000\
−0.0431 · π

![azulene, ωB97X (8,8), S1 S2 T1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_88_31A.svg)**a** 31A · 2.0000\
−0.4511 · π

(b, g)

![azulene, ωB97X (8,8), S1 S2 T1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_88_37A.svg)**g** 37A · 0.0000\
−0.0533 · π

![azulene, ωB97X (8,8), S1 S2 T1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_88_32A.svg)**b** 32A · 2.0000\
−0.4159 · π

(c, f)

![azulene, ωB97X (8,8), S1 S2 T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_88_36A.svg)**f** 36A · 0.0001\
−0.1927 · π

![azulene, ωB97X (8,8), S1 S2 T1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_88_33A.svg)**c** 33A · 1.9999\
−0.3423 · π

(d, e)

![azulene, ωB97X (8,8), S1 S2 T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_88_35A.svg)**e** 35A · 0.0008\
−0.2036 · π

![azulene, ωB97X (8,8), S1 S2 T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_88_34A.svg)**d** 34A · 1.9992\
−0.2992 · π

[← twisted N-phenylpyrrole](https://reksstudio.github.io/main/results/quest/quest6-twisted-n-phenylpyrrole/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest7-azulene) · [benzothiadiazole (QUEST7) →](https://reksstudio.github.io/main/results/quest/quest7-benzothiadiazole/index.md)

## Linked files

[inputs/quest/quest6_azulene_bh_22_S1.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_22_S1.py.txt)

[inputs/quest/quest6_azulene_bh_22_T1.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_22_T1.py.txt)

[inputs/quest/quest6_azulene_bh_22_T2.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_22_T2.py.txt)

[inputs/quest/quest6_azulene_bh_44_S1.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_44_S1.py.txt)

[inputs/quest/quest6_azulene_bh_44_Q7S2.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_44_Q7S2.py.txt)

[inputs/quest/quest6_azulene_bh_44_T1.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_44_T1.py.txt)

[inputs/quest/quest6_azulene_bh_44_T2.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_44_T2.py.txt)

[inputs/quest/quest6_azulene_bh_66.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_66.py.txt)

[inputs/quest/quest6_azulene_bh_88.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_88.py.txt)

[inputs/quest/quest6_azulene_m08_22.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_22.py.txt)

[inputs/quest/quest6_azulene_m08_22_T1.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_22_T1.py.txt)

[inputs/quest/quest6_azulene_m08_22_T2.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_22_T2.py.txt)

[inputs/quest/quest6_azulene_m08_44_S1.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_44_S1.py.txt)

[inputs/quest/quest6_azulene_m08_44.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_44.py.txt)

[inputs/quest/quest6_azulene_m08_44_T1.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_44_T1.py.txt)

[inputs/quest/quest6_azulene_m08_66.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_66.py.txt)

[inputs/quest/quest6_azulene_m08_88_S1.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_88_S1.py.txt)

[inputs/quest/quest6_azulene_m08_88.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_88.py.txt)

[inputs/quest/quest6_azulene_wb_22_S1.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_22_S1.py.txt)

[inputs/quest/quest6_azulene_wb_22_T1.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_22_T1.py.txt)

[inputs/quest/quest6_azulene_wb_22_T2.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_22_T2.py.txt)

[inputs/quest/quest6_azulene_wb_44_S1.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_44_S1.py.txt)

[inputs/quest/quest6_azulene_wb_44.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_44.py.txt)

[inputs/quest/quest6_azulene_wb_44_T1.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_44_T1.py.txt)

[inputs/quest/quest6_azulene_wb_44_T2.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_44_T2.py.txt)

[inputs/quest/quest6_azulene_wb_66.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_66.py.txt)

[inputs/quest/quest6_azulene_wb_88.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_88.py.txt)
