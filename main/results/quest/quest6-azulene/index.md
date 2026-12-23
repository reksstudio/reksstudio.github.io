# azulene (QUEST6) — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest6-azulene/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# azulene

QUEST6: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2: order in the TBE list of QUEST6, which holds intramolecular charge-transfer states only; S1 is in general not the lowest singlet.

[azulene in QUEST7](https://reksstudio.github.io/main/results/quest/quest7-azulene/index.md): S1, S2, T1 and T2.

[S1](#s1) · [S2](#s2) · [Orbitals](#orbitals)

![azulene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_azulene.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: A<sub>1</sub> 3.85 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 6.364 | +2.514 | A<sub>1</sub> | 2(π→π<sup>\*</sup>) |
| | [**(4,4)**](#bh-44) | **3.889** | **+0.039** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.797 | −0.053 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 3.798 | −0.052 | A<sub>1</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 6.305 | +2.455 | A<sub>1</sub> | 2(π→π<sup>\*</sup>) |
| | [**(4,4)**](#m08-44) | **3.650** | **−0.200** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 3.598 | −0.252 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 3.624 | −0.226 | A<sub>1</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s1) | 6.513 | +2.663 | A<sub>1</sub> | 2(π→π<sup>\*</sup>) |
| | [**(4,4)**](#wb-44) | **3.911** | **+0.061** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.000 | +0.150 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 3.913 | +0.063 | A<sub>1</sub> | π→π<sup>\*</sup> |

### S2 {#s2}

TBE: B<sub>2</sub> 4.50 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **4.965** | **+0.465** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s2) | 4.989 | +0.489 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 5.414 | +0.914 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 5.263 | +0.763 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 4.900 | +0.400 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44-s2) | **4.900** | **+0.400** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 5.278 | +0.778 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 5.284 | +0.784 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22) | **5.074** | **+0.574** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s2) | 5.108 | +0.608 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 5.563 | +1.063 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 5.631 | +1.131 | B<sub>2</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_22_S1.py.txt)

(a, b)

![azulene, BH\&HLYP (2,2), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_22_S1_35A.svg)**b** 35A · 0.0000\
−0.1457 · π

![azulene, BH\&HLYP (2,2), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_22_S1_34A.svg)**a** 34A · 2.0000\
−0.2468 · π

**S2**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_22.py.txt)

(a, b)

![azulene, BH\&HLYP (2,2), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_22_35A.svg)**b** 35A · 0.0000\
−0.1096 · π

![azulene, BH\&HLYP (2,2), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_22_33A.svg)**a** 33A · 2.0000\
−0.2850 · π

### BH\&HLYP, (4,4)

**S1**

SA: PPS1, OSS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_44.py.txt)

(a, d)

![azulene, BH\&HLYP (4,4), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_44_35A.svg)**d** 35A · 0.0009\
−0.1688 · π

![azulene, BH\&HLYP (4,4), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_44_33A.svg)**a** 33A · 1.9991\
−0.2857 · π

(b, c)

![azulene, BH\&HLYP (4,4), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_44_36A.svg)**c** 36A · 0.0010\
−0.1113 · π

![azulene, BH\&HLYP (4,4), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_44_34A.svg)**b** 34A · 1.9990\
−0.2479 · π

S2

SA: PPS1, OSS4 (b→d); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_44_S2.py.txt)

(a, d)

![azulene, BH\&HLYP (4,4), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_44_S2_36A.svg)**d** 36A · 0.0000\
−0.1156 · π

![azulene, BH\&HLYP (4,4), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_44_S2_32A.svg)**a** 32A · 2.0000\
−0.3570 · π

(b, c)

![azulene, BH\&HLYP (4,4), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_44_S2_35A.svg)**c** 35A · 0.0005\
−0.1885 · π

![azulene, BH\&HLYP (4,4), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_44_S2_33A.svg)**b** 33A · 1.9995\
−0.2907 · π

### BH\&HLYP, (6,6)

S1, S2

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_66.py.txt)

(a, f)

![azulene, BH\&HLYP (6,6), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_66_37A.svg)**f** 37A · 0.0000\
−0.0348 · π<sup>f</sup>

![azulene, BH\&HLYP (6,6), S1 S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_66_32A.svg)**a** 32A · 2.0000\
−0.3641 · π

(b, e)

![azulene, BH\&HLYP (6,6), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_66_35A.svg)**e** 35A · 0.0004\
−0.1454 · π

![azulene, BH\&HLYP (6,6), S1 S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_66_33A.svg)**b** 33A · 1.9996\
−0.2935 · π

(c, d)

![azulene, BH\&HLYP (6,6), S1 S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_66_36A.svg)**d** 36A · 0.0005\
−0.1387 · π

![azulene, BH\&HLYP (6,6), S1 S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_66_34A.svg)**c** 34A · 1.9995\
−0.2550 · π

### BH\&HLYP, (8,8)

S1, S2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_88.py.txt)

(a, h)

![azulene, BH\&HLYP (8,8), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_88_37A.svg)**h** 37A · 0.0000\
−0.0341 · π

![azulene, BH\&HLYP (8,8), S1 S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_88_33A.svg)**a** 33A · 2.0000\
−0.2957 · π

(b, g)

![azulene, BH\&HLYP (8,8), S1 S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_88_38A.svg)**g** 38A · 0.0000\
−0.0233 · π<sup>f</sup>

![azulene, BH\&HLYP (8,8), S1 S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_88_32A.svg)**b** 32A · 2.0000\
−0.3697 · π

(c, f)

![azulene, BH\&HLYP (8,8), S1 S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_88_36A.svg)**f** 36A · 0.0000\
−0.1501 · π

![azulene, BH\&HLYP (8,8), S1 S2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_88_31A.svg)**c** 31A · 2.0000\
−0.4074 · π

(d, e)

![azulene, BH\&HLYP (8,8), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_88_35A.svg)**e** 35A · 0.0005\
−0.1718 · π

![azulene, BH\&HLYP (8,8), S1 S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/bh_88_34A.svg)**d** 34A · 1.9995\
−0.2569 · π

### M08-SO, (2,2)

S1

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_22.py.txt)

(a, b)

![azulene, M08-SO (2,2), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_22_35A.svg)**b** 35A · 0.0000\
−0.1608 · π

![azulene, M08-SO (2,2), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_22_34A.svg)**a** 34A · 2.0000\
−0.2617 · π

S2

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_22_S2.py.txt)

(a, b)

![azulene, M08-SO (2,2), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_22_S2_35A.svg)**b** 35A · 0.0000\
−0.1258 · π

![azulene, M08-SO (2,2), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_22_S2_33A.svg)**a** 33A · 2.0000\
−0.3007 · π

### M08-SO, (4,4)

**S1**

SA: PPS1, OSS1 (a→d); triplet configuration T_PPS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_44.py.txt)

(a, d)

![azulene, M08-SO (4,4), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_44_36A.svg)**d** 36A · 0.0000\
−0.1304 · π

![azulene, M08-SO (4,4), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_44_33A.svg)**a** 33A · 2.0000\
−0.3051 · π

(b, c)

![azulene, M08-SO (4,4), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_44_35A.svg)**c** 35A · 0.0000\
−0.1801 · π

![azulene, M08-SO (4,4), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_44_34A.svg)**b** 34A · 2.0000\
−0.2622 · π

**S2**

SA: PPS1, OSS4 (b→d); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_44_S2.py.txt)

(a, d)

![azulene, M08-SO (4,4), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_44_S2_36A.svg)**d** 36A · 0.0000\
−0.1315 · π

![azulene, M08-SO (4,4), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_44_S2_32A.svg)**a** 32A · 2.0000\
−0.3723 · π

(b, c)

![azulene, M08-SO (4,4), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_44_S2_35A.svg)**c** 35A · 0.0002\
−0.2009 · π

![azulene, M08-SO (4,4), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_44_S2_33A.svg)**b** 33A · 1.9998\
−0.3058 · π

### M08-SO, (6,6)

S1, S2

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_66.py.txt)

(a, f)

![azulene, M08-SO (6,6), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_66_37A.svg)**f** 37A · 0.0000\
−0.0558 · π<sup>f</sup>

![azulene, M08-SO (6,6), S1 S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_66_32A.svg)**a** 32A · 2.0000\
−0.3804 · π

(b, e)

![azulene, M08-SO (6,6), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_66_35A.svg)**e** 35A · 0.0001\
−0.1625 · π

![azulene, M08-SO (6,6), S1 S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_66_33A.svg)**b** 33A · 1.9999\
−0.3128 · π

(c, d)

![azulene, M08-SO (6,6), S1 S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_66_36A.svg)**d** 36A · 0.0001\
−0.1579 · π

![azulene, M08-SO (6,6), S1 S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_66_34A.svg)**c** 34A · 1.9999\
−0.2737 · π

### M08-SO, (8,8)

S1, S2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS4 (d→e), T_PPS3 (c→f), T_PPS57 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_88.py.txt)

(a, h)

![azulene, M08-SO (8,8), S1 S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_88_38A.svg)**h** 38A · 0.0000\
−0.0408 · π

![azulene, M08-SO (8,8), S1 S2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_88_31A.svg)**a** 31A · 2.0000\
−0.3885 · π

(b, g)

![azulene, M08-SO (8,8), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_88_37A.svg)**g** 37A · 0.0000\
−0.0518 · π<sup>f</sup>

![azulene, M08-SO (8,8), S1 S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_88_32A.svg)**b** 32A · 2.0000\
−0.3770 · π

(c, f)

![azulene, M08-SO (8,8), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_88_35A.svg)**f** 35A · 0.0000\
−0.1701 · π

![azulene, M08-SO (8,8), S1 S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_88_33A.svg)**c** 33A · 2.0000\
−0.3339 · π

(d, e)

![azulene, M08-SO (8,8), S1 S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_88_36A.svg)**e** 36A · 0.0001\
−0.1671 · π

![azulene, M08-SO (8,8), S1 S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/m08_88_34A.svg)**d** 34A · 1.9999\
−0.2661 · π

### ωB97X, (2,2)

S1

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_22_S1.py.txt)

(a, b)

![azulene, ωB97X (2,2), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_22_S1_35A.svg)**b** 35A · 0.0000\
−0.1915 · π

![azulene, ωB97X (2,2), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_22_S1_34A.svg)**a** 34A · 2.0000\
−0.2942 · π

**S2**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_22.py.txt)

(a, b)

![azulene, ωB97X (2,2), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_22_35A.svg)**b** 35A · 0.0000\
−0.1536 · π

![azulene, ωB97X (2,2), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_22_33A.svg)**a** 33A · 2.0000\
−0.3326 · π

### ωB97X, (4,4)

**S1**

SA: PPS1, OSS3 (a→c), OSS4 (b→d); triplet configurations T_PPS3 (a→c), T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_44.py.txt)

(a, d)

![azulene, ωB97X (4,4), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_44_35A.svg)**d** 35A · 0.0009\
−0.1914 · π

![azulene, ωB97X (4,4), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_44_33A.svg)**a** 33A · 1.9991\
−0.3324 · π

(b, c)

![azulene, ωB97X (4,4), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_44_36A.svg)**c** 36A · 0.0008\
−0.1566 · π

![azulene, ωB97X (4,4), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_44_34A.svg)**b** 34A · 1.9992\
−0.2939 · π

S2

SA: PPS1, OSS4 (b→d); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_44_S2.py.txt)

(a, d)

![azulene, ωB97X (4,4), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_44_S2_36A.svg)**d** 36A · 0.0000\
−0.1591 · π

![azulene, ωB97X (4,4), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_44_S2_32A.svg)**a** 32A · 2.0000\
−0.4097 · π

(b, c)

![azulene, ωB97X (4,4), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_44_S2_35A.svg)**c** 35A · 0.0007\
−0.2318 · π

![azulene, ωB97X (4,4), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_44_S2_33A.svg)**b** 33A · 1.9993\
−0.3388 · π

### ωB97X, (6,6)

S1, S2

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_66.py.txt)

(a, f)

![azulene, ωB97X (6,6), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_66_37A.svg)**f** 37A · 0.0000\
−0.0539 · π<sup>f</sup>

![azulene, ωB97X (6,6), S1 S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_66_32A.svg)**a** 32A · 2.0000\
−0.4152 · π

(b, e)

![azulene, ωB97X (6,6), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_66_35A.svg)**e** 35A · 0.0005\
−0.1892 · π

![azulene, ωB97X (6,6), S1 S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_66_33A.svg)**b** 33A · 1.9995\
−0.3408 · π

(c, d)

![azulene, ωB97X (6,6), S1 S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_66_36A.svg)**d** 36A · 0.0006\
−0.1785 · π

![azulene, ωB97X (6,6), S1 S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_66_34A.svg)**c** 34A · 1.9994\
−0.2997 · π

### ωB97X, (8,8)

S1, S2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_88.py.txt)

(a, h)

![azulene, ωB97X (8,8), S1 S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_88_38A.svg)**h** 38A · 0.0000\
−0.0431 · π

![azulene, ωB97X (8,8), S1 S2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_88_31A.svg)**a** 31A · 2.0000\
−0.4511 · π

(b, g)

![azulene, ωB97X (8,8), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_88_37A.svg)**g** 37A · 0.0000\
−0.0533 · π

![azulene, ωB97X (8,8), S1 S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_88_32A.svg)**b** 32A · 2.0000\
−0.4159 · π

(c, f)

![azulene, ωB97X (8,8), S1 S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_88_36A.svg)**f** 36A · 0.0001\
−0.1927 · π

![azulene, ωB97X (8,8), S1 S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_88_33A.svg)**c** 33A · 1.9999\
−0.3423 · π

(d, e)

![azulene, ωB97X (8,8), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_88_35A.svg)**e** 35A · 0.0008\
−0.2036 · π

![azulene, ωB97X (8,8), S1 S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_azulene/wb_88_34A.svg)**d** 34A · 1.9992\
−0.2992 · π

[← aniline](https://reksstudio.github.io/main/results/quest/quest6-aniline/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest6-azulene) · [benzonitrile →](https://reksstudio.github.io/main/results/quest/quest6-benzonitrile/index.md)

## Linked files

[inputs/quest/quest6_azulene_bh_22_S1.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_22_S1.py.txt)

[inputs/quest/quest6_azulene_bh_22.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_22.py.txt)

[inputs/quest/quest6_azulene_bh_44.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_44.py.txt)

[inputs/quest/quest6_azulene_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_44_S2.py.txt)

[inputs/quest/quest6_azulene_bh_66.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_66.py.txt)

[inputs/quest/quest6_azulene_bh_88.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_bh_88.py.txt)

[inputs/quest/quest6_azulene_m08_22.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_22.py.txt)

[inputs/quest/quest6_azulene_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_22_S2.py.txt)

[inputs/quest/quest6_azulene_m08_44.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_44.py.txt)

[inputs/quest/quest6_azulene_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_44_S2.py.txt)

[inputs/quest/quest6_azulene_m08_66.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_66.py.txt)

[inputs/quest/quest6_azulene_m08_88.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_m08_88.py.txt)

[inputs/quest/quest6_azulene_wb_22_S1.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_22_S1.py.txt)

[inputs/quest/quest6_azulene_wb_22.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_22.py.txt)

[inputs/quest/quest6_azulene_wb_44.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_44.py.txt)

[inputs/quest/quest6_azulene_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_44_S2.py.txt)

[inputs/quest/quest6_azulene_wb_66.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_66.py.txt)

[inputs/quest/quest6_azulene_wb_88.py](https://reksstudio.github.io/inputs/quest/quest6_azulene_wb_88.py.txt)
