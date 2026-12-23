# quinoxaline (QUEST7) — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest7-quinoxaline/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# quinoxaline

QUEST7: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST7.

[quinoxaline in QUEST6](https://reksstudio.github.io/main/results/quest/quest6-quinoxaline/index.md): S1 and S2.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![quinoxaline: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_quinoxaline.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>1</sub> 3.80 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 4.098 | +0.298 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44-s1) | **3.789** | **−0.011** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 4.136 | +0.336 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s1) | 4.149 | +0.349 | B<sub>1</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s1) | 3.849 | +0.049 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44-s1) | **3.756** | **−0.044** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s1) | 3.864 | +0.064 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s1) | 3.908 | +0.108 | B<sub>1</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s1) | 3.944 | +0.144 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-s1) | **3.809** | **+0.009** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s1) | 3.990 | +0.190 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s1) | 3.959 | +0.159 | B<sub>1</sub> | n→π<sup>\*</sup> |

### S2 {#s2}

TBE: A<sub>1</sub> 4.248 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 4.854 | +0.606 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 4.877 | +0.629 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 4.882 | +0.634 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88-s2) | **4.533** | **+0.285** | A<sub>1</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 4.906 | +0.658 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 4.857 | +0.609 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.957 | +0.709 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88-s2) | **4.604** | **+0.356** | A<sub>1</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 5.133 | +0.885 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 5.201 | +0.953 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 5.113 | +0.865 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88-q7s2) | **4.835** | **+0.587** | A<sub>1</sub> | π→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>2</sub> 3.255 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 3.387 | +0.132 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 3.636 | +0.381 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.508 | +0.253 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88-t1) | **3.248** | **−0.007** | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 3.548 | +0.293 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s2) | 3.780 | +0.525 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 3.631 | +0.376 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88-t1) | **3.314** | **+0.059** | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 3.510 | +0.255 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 3.804 | +0.549 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-t1) | 3.436 | +0.181 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88-t1) | **3.275** | **+0.020** | B<sub>2</sub> | π→π<sup>\*</sup> |

### T2 {#t2}

TBE: B<sub>1</sub> 3.352 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 3.693 | +0.341 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44-t2) | **3.372** | **+0.020** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 3.726 | +0.374 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s1) | 3.687 | +0.335 | B<sub>1</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s1) | 3.554 | +0.202 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44-t2) | **3.349** | **−0.003** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s1) | 3.571 | +0.219 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s1) | 3.581 | +0.229 | B<sub>1</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s1) | 3.572 | +0.220 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-t2) | **3.330** | **−0.022** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s1) | 3.620 | +0.268 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s1) | 3.546 | +0.194 | B<sub>1</sub> | n→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_22_S1.py.txt)

(a, b)

![quinoxaline, BH\&HLYP (2,2), S1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_22_S1_35A.svg)**b** 35A · 0.0000\
−0.1814 · π

![quinoxaline, BH\&HLYP (2,2), S1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_22_S1_32A.svg)**a** 32A · 2.0000\
−0.3379 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_22_S2.py.txt)

(a, b)

![quinoxaline, BH\&HLYP (2,2), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_22_S2_35A.svg)**b** 35A · 0.0000\
−0.1404 · π

![quinoxaline, BH\&HLYP (2,2), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_22_S2_33A.svg)**a** 33A · 2.0000\
−0.3124 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_22.py.txt)

(a, b)

![quinoxaline, BH\&HLYP (2,2), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_22_35A.svg)**b** 35A · 0.0000\
−0.1366 · π

![quinoxaline, BH\&HLYP (2,2), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_22_34A.svg)**a** 34A · 2.0000\
−0.2991 · π

### BH\&HLYP, (4,4)

**S1**

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_44_S1.py.txt)

(a, d)

![quinoxaline, BH\&HLYP (4,4), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_44_S1_36A.svg)**d** 36A · 0.0000\
−0.1091 · π

![quinoxaline, BH\&HLYP (4,4), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_44_S1_30A.svg)**a** 30A · 2.0000\
−0.4212 · σ

(b, c)

![quinoxaline, BH\&HLYP (4,4), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_44_S1_35A.svg)**c** 35A · 0.0000\
−0.1884 · π

![quinoxaline, BH\&HLYP (4,4), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_44_S1_32A.svg)**b** 32A · 2.0000\
−0.3461 · σ

S2, T1

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_44.py.txt)

(a, d)

![quinoxaline, BH\&HLYP (4,4), S2 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_44_36A.svg)**d** 36A · 0.0000\
−0.0889 · π

![quinoxaline, BH\&HLYP (4,4), S2 T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_44_33A.svg)**a** 33A · 2.0000\
−0.3070 · π

(b, c)

![quinoxaline, BH\&HLYP (4,4), S2 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_44_35A.svg)**c** 35A · 0.0000\
−0.1319 · π

![quinoxaline, BH\&HLYP (4,4), S2 T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_44_34A.svg)**b** 34A · 2.0000\
−0.2994 · π

**T2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_44_T2.py.txt)

(a, d)

![quinoxaline, BH\&HLYP (4,4), T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_44_T2_36A.svg)**d** 36A · 0.0000\
−0.1088 · π

![quinoxaline, BH\&HLYP (4,4), T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_44_T2_30A.svg)**a** 30A · 2.0000\
−0.4226 · σ

(b, c)

![quinoxaline, BH\&HLYP (4,4), T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_44_T2_35A.svg)**c** 35A · 0.0000\
−0.1903 · π

![quinoxaline, BH\&HLYP (4,4), T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_44_T2_32A.svg)**b** 32A · 2.0000\
−0.3431 · σ

### BH\&HLYP, (6,6)

S1, S2, T2

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_66_S2.py.txt)

(a, f)

![quinoxaline, BH\&HLYP (6,6), S1 S2 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_66_S2_35A.svg)**f** 35A · 0.0000\
−0.1551 · π

![quinoxaline, BH\&HLYP (6,6), S1 S2 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_66_S2_32A.svg)**a** 32A · 2.0000\
−0.3195 · σ

(b, e)

![quinoxaline, BH\&HLYP (6,6), S1 S2 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_66_S2_36A.svg)**e** 36A · 0.0000\
−0.0916 · π

![quinoxaline, BH\&HLYP (6,6), S1 S2 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_66_S2_33A.svg)**b** 33A · 2.0000\
−0.3092 · π

(c, d)

![quinoxaline, BH\&HLYP (6,6), S1 S2 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_66_S2_37A.svg)**d** 37A · 0.0000\
−0.0858 · π

![quinoxaline, BH\&HLYP (6,6), S1 S2 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_66_S2_34A.svg)**c** 34A · 2.0000\
−0.2995 · π

T1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_66.py.txt)

(a, f)

![quinoxaline, BH\&HLYP (6,6), T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_66_37A.svg)**f** 37A · 0.0000\
−0.0827 · π

![quinoxaline, BH\&HLYP (6,6), T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_66_31A.svg)**a** 31A · 2.0000\
−0.3944 · π

(b, e)

![quinoxaline, BH\&HLYP (6,6), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_66_36A.svg)**e** 36A · 0.0000\
−0.0949 · π

![quinoxaline, BH\&HLYP (6,6), T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_66_33A.svg)**b** 33A · 2.0000\
−0.3103 · π

(c, d)

![quinoxaline, BH\&HLYP (6,6), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_66_35A.svg)**d** 35A · 0.0001\
−0.1413 · π

![quinoxaline, BH\&HLYP (6,6), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_66_34A.svg)**c** 34A · 1.9999\
−0.3043 · π

### BH\&HLYP, (8,8)

S1, T2

SA: PPS1, OSS85 (a→e); triplet configuration T_PPS85 (a→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_88_S1.py.txt)

(a, h)

![quinoxaline, BH\&HLYP (8,8), S1 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_S1_38A.svg)**h** 38A · 0.0000\
−0.0868 · π

![quinoxaline, BH\&HLYP (8,8), S1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_S1_32A.svg)**a** 32A · 2.0000\
−0.3477 · σ

(b, g)

![quinoxaline, BH\&HLYP (8,8), S1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_S1_37A.svg)**g** 37A · 0.0000\
−0.1513 · π

![quinoxaline, BH\&HLYP (8,8), S1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_S1_29A.svg)**b** 29A · 2.0000\
−0.4141 · π

(c, f)

![quinoxaline, BH\&HLYP (8,8), S1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_S1_36A.svg)**f** 36A · 0.0000\
−0.1763 · π

![quinoxaline, BH\&HLYP (8,8), S1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_S1_33A.svg)**c** 33A · 2.0000\
−0.3181 · π

(d, e)

![quinoxaline, BH\&HLYP (8,8), S1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_S1_35A.svg)**e** 35A · 0.0000\
−0.2127 · π

![quinoxaline, BH\&HLYP (8,8), S1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_S1_34A.svg)**d** 34A · 2.0000\
−0.3116 · π

**S2**

SA: PPS1, OSS7 (c→e), OSS8 (d→f), OSS85 (a→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_88_S2.py.txt)

(a, h)

![quinoxaline, BH\&HLYP (8,8), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_S2_38A.svg)**h** 38A · 0.0000\
−0.0880 · π

![quinoxaline, BH\&HLYP (8,8), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_S2_29A.svg)**a** 29A · 2.0000\
−0.4216 · π

(b, g)

![quinoxaline, BH\&HLYP (8,8), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_S2_35A.svg)**g** 35A · 0.0000\
−0.1700 · π

![quinoxaline, BH\&HLYP (8,8), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_S2_30A.svg)**b** 30A · 2.0000\
−0.4024 · π

(c, f)

![quinoxaline, BH\&HLYP (8,8), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_S2_37A.svg)**f** 37A · 0.0000\
−0.1261 · π

![quinoxaline, BH\&HLYP (8,8), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_S2_33A.svg)**c** 33A · 2.0000\
−0.3161 · π

(d, e)

![quinoxaline, BH\&HLYP (8,8), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_S2_36A.svg)**e** 36A · 0.0000\
−0.1620 · π

![quinoxaline, BH\&HLYP (8,8), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_S2_34A.svg)**d** 34A · 2.0000\
−0.3072 · π

**T1**

SA: PPS1, OSS7 (c→e); triplet configurations T_PPS7 (c→e), T_PPS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_88_T1.py.txt)

(a, h)

![quinoxaline, BH\&HLYP (8,8), T1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_T1_38A.svg)**h** 38A · 0.0000\
−0.0870 · π

![quinoxaline, BH\&HLYP (8,8), T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_T1_29A.svg)**a** 29A · 2.0000\
−0.4222 · π

(b, g)

![quinoxaline, BH\&HLYP (8,8), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_T1_36A.svg)**g** 36A · 0.0000\
−0.1685 · π

![quinoxaline, BH\&HLYP (8,8), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_T1_30A.svg)**b** 30A · 2.0000\
−0.4037 · π

(c, f)

![quinoxaline, BH\&HLYP (8,8), T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_T1_37A.svg)**f** 37A · 0.0000\
−0.1445 · π

![quinoxaline, BH\&HLYP (8,8), T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_T1_32A.svg)**c** 32A · 2.0000\
−0.3195 · π

(d, e)

![quinoxaline, BH\&HLYP (8,8), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_T1_35A.svg)**e** 35A · 0.0000\
−0.1756 · π

![quinoxaline, BH\&HLYP (8,8), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_T1_34A.svg)**d** 34A · 2.0000\
−0.3124 · π

### M08-SO, (2,2)

S1, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_22_S1.py.txt)

(a, b)

![quinoxaline, M08-SO (2,2), S1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_22_S1_35A.svg)**b** 35A · 0.0000\
−0.1926 · π

![quinoxaline, M08-SO (2,2), S1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_22_S1_32A.svg)**a** 32A · 2.0000\
−0.3401 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_22_S2.py.txt)

(a, b)

![quinoxaline, M08-SO (2,2), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_22_S2_35A.svg)**b** 35A · 0.0000\
−0.1546 · π

![quinoxaline, M08-SO (2,2), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_22_S2_32A.svg)**a** 32A · 2.0000\
−0.3279 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_22.py.txt)

(a, b)

![quinoxaline, M08-SO (2,2), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_22_35A.svg)**b** 35A · 0.0000\
−0.1546 · π

![quinoxaline, M08-SO (2,2), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_22_34A.svg)**a** 34A · 2.0000\
−0.3145 · π

### M08-SO, (4,4)

**S1**

SA: PPS1, OSS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_44_S1.py.txt)

(a, d)

![quinoxaline, M08-SO (4,4), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_44_S1_36A.svg)**d** 36A · 0.0000\
−0.1280 · π

![quinoxaline, M08-SO (4,4), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_44_S1_30A.svg)**a** 30A · 2.0000\
−0.4323 · σ

(b, c)

![quinoxaline, M08-SO (4,4), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_44_S1_35A.svg)**c** 35A · 0.0000\
−0.2178 · π

![quinoxaline, M08-SO (4,4), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_44_S1_32A.svg)**b** 32A · 2.0000\
−0.3411 · σ

S2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_44.py.txt)

(a, d)

![quinoxaline, M08-SO (4,4), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_44_36A.svg)**d** 36A · 0.0000\
−0.1328 · π

![quinoxaline, M08-SO (4,4), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_44_33A.svg)**a** 33A · 2.0000\
−0.3252 · π

(b, c)

![quinoxaline, M08-SO (4,4), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_44_35A.svg)**c** 35A · 0.0000\
−0.1490 · π

![quinoxaline, M08-SO (4,4), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_44_34A.svg)**b** 34A · 2.0000\
−0.3214 · π

T1

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_44_S2.py.txt)

(a, d)

![quinoxaline, M08-SO (4,4), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_44_S2_36A.svg)**d** 36A · 0.0000\
−0.1087 · π

![quinoxaline, M08-SO (4,4), T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_44_S2_33A.svg)**a** 33A · 2.0000\
−0.3237 · π

(b, c)

![quinoxaline, M08-SO (4,4), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_44_S2_35A.svg)**c** 35A · 0.0000\
−0.1491 · π

![quinoxaline, M08-SO (4,4), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_44_S2_34A.svg)**b** 34A · 2.0000\
−0.3153 · π

**T2**

SA: PPS1, OSS2 (b→c), OSS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_44_T2.py.txt)

(a, d)

![quinoxaline, M08-SO (4,4), T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_44_T2_36A.svg)**d** 36A · 0.0000\
−0.1272 · π

![quinoxaline, M08-SO (4,4), T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_44_T2_31A.svg)**a** 31A · 2.0000\
−0.4168 · σ

(b, c)

![quinoxaline, M08-SO (4,4), T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_44_T2_35A.svg)**c** 35A · 0.0000\
−0.2053 · π

![quinoxaline, M08-SO (4,4), T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_44_T2_32A.svg)**b** 32A · 2.0000\
−0.3438 · σ

### M08-SO, (6,6)

S1, T2

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_66_S1.py.txt)

(a, f)

![quinoxaline, M08-SO (6,6), S1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_66_S1_35A.svg)**f** 35A · 0.0000\
−0.1690 · π

![quinoxaline, M08-SO (6,6), S1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_66_S1_33A.svg)**a** 33A · 2.0000\
−0.3244 · σ

(b, e)

![quinoxaline, M08-SO (6,6), S1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_66_S1_36A.svg)**e** 36A · 0.0000\
−0.1112 · π

![quinoxaline, M08-SO (6,6), S1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_66_S1_32A.svg)**b** 32A · 2.0000\
−0.3255 · π

(c, d)

![quinoxaline, M08-SO (6,6), S1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_66_S1_37A.svg)**d** 37A · 0.0000\
−0.1051 · π

![quinoxaline, M08-SO (6,6), S1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_66_S1_34A.svg)**c** 34A · 2.0000\
−0.3153 · π

S2, T1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_66.py.txt)

(a, f)

![quinoxaline, M08-SO (6,6), S2 T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_66_37A.svg)**f** 37A · 0.0000\
−0.1032 · π

![quinoxaline, M08-SO (6,6), S2 T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_66_30A.svg)**a** 30A · 2.0000\
−0.4096 · π

(b, e)

![quinoxaline, M08-SO (6,6), S2 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_66_36A.svg)**e** 36A · 0.0000\
−0.1143 · π

![quinoxaline, M08-SO (6,6), S2 T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_66_33A.svg)**b** 33A · 2.0000\
−0.3269 · π

(c, d)

![quinoxaline, M08-SO (6,6), S2 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_66_35A.svg)**d** 35A · 0.0000\
−0.1596 · π

![quinoxaline, M08-SO (6,6), S2 T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_66_34A.svg)**c** 34A · 2.0000\
−0.3211 · π

### M08-SO, (8,8)

S1, T2

SA: PPS1, OSS85 (a→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_88_S1.py.txt)

(a, h)

![quinoxaline, M08-SO (8,8), S1 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_S1_38A.svg)**h** 38A · 0.0000\
−0.0964 · π

![quinoxaline, M08-SO (8,8), S1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_S1_32A.svg)**a** 32A · 2.0000\
−0.3461 · σ

(b, g)

![quinoxaline, M08-SO (8,8), S1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_S1_37A.svg)**g** 37A · 0.0000\
−0.1652 · π

![quinoxaline, M08-SO (8,8), S1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_S1_29A.svg)**b** 29A · 2.0000\
−0.4298 · π

(c, f)

![quinoxaline, M08-SO (8,8), S1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_S1_36A.svg)**f** 36A · 0.0000\
−0.1884 · π

![quinoxaline, M08-SO (8,8), S1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_S1_33A.svg)**c** 33A · 2.0000\
−0.3370 · π

(d, e)

![quinoxaline, M08-SO (8,8), S1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_S1_35A.svg)**e** 35A · 0.0000\
−0.2341 · π

![quinoxaline, M08-SO (8,8), S1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_S1_34A.svg)**d** 34A · 2.0000\
−0.3314 · π

**S2**

SA: PPS1, OSS7 (c→e), OSS8 (d→f), OSS85 (a→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_88_S2.py.txt)

(a, h)

![quinoxaline, M08-SO (8,8), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_S2_38A.svg)**h** 38A · 0.0000\
−0.0989 · π

![quinoxaline, M08-SO (8,8), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_S2_29A.svg)**a** 29A · 2.0000\
−0.4362 · π

(b, g)

![quinoxaline, M08-SO (8,8), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_S2_35A.svg)**g** 35A · 0.0000\
−0.1817 · π

![quinoxaline, M08-SO (8,8), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_S2_30A.svg)**b** 30A · 2.0000\
−0.4173 · π

(c, f)

![quinoxaline, M08-SO (8,8), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_S2_37A.svg)**f** 37A · 0.0000\
−0.1407 · π

![quinoxaline, M08-SO (8,8), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_S2_32A.svg)**c** 32A · 2.0000\
−0.3315 · π

(d, e)

![quinoxaline, M08-SO (8,8), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_S2_36A.svg)**e** 36A · 0.0000\
−0.1766 · π

![quinoxaline, M08-SO (8,8), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_S2_34A.svg)**d** 34A · 2.0000\
−0.3222 · π

**T1**

SA: PPS1, OSS4 (d→e); triplet configuration T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_88_T1.py.txt)

(a, h)

![quinoxaline, M08-SO (8,8), T1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_T1_38A.svg)**h** 38A · 0.0000\
−0.1027 · π

![quinoxaline, M08-SO (8,8), T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_T1_29A.svg)**a** 29A · 2.0000\
−0.4393 · π

(b, g)

![quinoxaline, M08-SO (8,8), T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_T1_37A.svg)**g** 37A · 0.0000\
−0.1771 · π

![quinoxaline, M08-SO (8,8), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_T1_30A.svg)**b** 30A · 2.0000\
−0.4177 · π

(c, f)

![quinoxaline, M08-SO (8,8), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_T1_35A.svg)**f** 35A · 0.0000\
−0.2000 · π

![quinoxaline, M08-SO (8,8), T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_T1_32A.svg)**c** 32A · 2.0000\
−0.3420 · π

(d, e)

![quinoxaline, M08-SO (8,8), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_T1_36A.svg)**e** 36A · 0.0000\
−0.1878 · π

![quinoxaline, M08-SO (8,8), T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_T1_33A.svg)**d** 33A · 2.0000\
−0.3314 · π

### ωB97X, (2,2)

S1, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_22_S1.py.txt)

(a, b)

![quinoxaline, ωB97X (2,2), S1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_22_S1_35A.svg)**b** 35A · 0.0000\
−0.2244 · π

![quinoxaline, ωB97X (2,2), S1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_22_S1_32A.svg)**a** 32A · 2.0000\
−0.3719 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_22_S2.py.txt)

(a, b)

![quinoxaline, ωB97X (2,2), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_22_S2_35A.svg)**b** 35A · 0.0000\
−0.1802 · π

![quinoxaline, ωB97X (2,2), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_22_S2_32A.svg)**a** 32A · 2.0000\
−0.3627 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_22.py.txt)

(a, b)

![quinoxaline, ωB97X (2,2), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_22_35A.svg)**b** 35A · 0.0000\
−0.1797 · π

![quinoxaline, ωB97X (2,2), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_22_34A.svg)**a** 34A · 2.0000\
−0.3483 · π

### ωB97X, (4,4)

**S1**

SA: PPS1, OSS2 (b→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_44_S1.py.txt)

(a, d)

![quinoxaline, ωB97X (4,4), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_44_S1_36A.svg)**d** 36A · 0.0000\
−0.1538 · π

![quinoxaline, ωB97X (4,4), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_44_S1_31A.svg)**a** 31A · 2.0000\
−0.4461 · σ

(b, c)

![quinoxaline, ωB97X (4,4), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_44_S1_35A.svg)**c** 35A · 0.0000\
−0.2424 · π

![quinoxaline, ωB97X (4,4), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_44_S1_32A.svg)**b** 32A · 2.0000\
−0.3872 · σ

S2, T1

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_44.py.txt)

(a, d)

![quinoxaline, ωB97X (4,4), S2 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_44_36A.svg)**d** 36A · 0.0000\
−0.1317 · π

![quinoxaline, ωB97X (4,4), S2 T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_44_32A.svg)**a** 32A · 2.0000\
−0.3565 · π

(b, c)

![quinoxaline, ωB97X (4,4), S2 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_44_35A.svg)**c** 35A · 0.0000\
−0.1710 · π

![quinoxaline, ωB97X (4,4), S2 T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_44_34A.svg)**b** 34A · 2.0000\
−0.3489 · π

**T2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_44_T2.py.txt)

(a, d)

![quinoxaline, ωB97X (4,4), T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_44_T2_36A.svg)**d** 36A · 0.0000\
−0.1525 · π

![quinoxaline, ωB97X (4,4), T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_44_T2_31A.svg)**a** 31A · 2.0000\
−0.4515 · σ

(b, c)

![quinoxaline, ωB97X (4,4), T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_44_T2_35A.svg)**c** 35A · 0.0000\
−0.2392 · π

![quinoxaline, ωB97X (4,4), T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_44_T2_32A.svg)**b** 32A · 2.0000\
−0.3873 · σ

### ωB97X, (6,6)

S1, T2

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_66_S1.py.txt)

(a, f)

![quinoxaline, ωB97X (6,6), S1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_66_S1_35A.svg)**f** 35A · 0.0000\
−0.1961 · π

![quinoxaline, ωB97X (6,6), S1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_66_S1_33A.svg)**a** 33A · 2.0000\
−0.3540 · σ

(b, e)

![quinoxaline, ωB97X (6,6), S1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_66_S1_36A.svg)**e** 36A · 0.0000\
−0.1338 · π

![quinoxaline, ωB97X (6,6), S1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_66_S1_32A.svg)**b** 32A · 2.0000\
−0.3587 · π

(c, d)

![quinoxaline, ωB97X (6,6), S1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_66_S1_37A.svg)**d** 37A · 0.0000\
−0.1304 · π

![quinoxaline, ωB97X (6,6), S1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_66_S1_34A.svg)**c** 34A · 2.0000\
−0.3497 · π

S2

SA: PPS1, OSS5 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_66_S2.py.txt)

(a, f)

![quinoxaline, ωB97X (6,6), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_66_S2_37A.svg)**f** 37A · 0.0000\
−0.1846 · π

![quinoxaline, ωB97X (6,6), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_66_S2_30A.svg)**a** 30A · 2.0000\
−0.4560 · π

(b, e)

![quinoxaline, ωB97X (6,6), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_66_S2_36A.svg)**e** 36A · 0.0000\
−0.1865 · π

![quinoxaline, ωB97X (6,6), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_66_S2_32A.svg)**b** 32A · 2.0000\
−0.3717 · π

(c, d)

![quinoxaline, ωB97X (6,6), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_66_S2_35A.svg)**d** 35A · 0.0000\
−0.2126 · π

![quinoxaline, ωB97X (6,6), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_66_S2_33A.svg)**c** 33A · 2.0000\
−0.3629 · π

T1

SA: PPS1, OSS5 (b→d), OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_66_T1.py.txt)

(a, f)

![quinoxaline, ωB97X (6,6), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_66_T1_36A.svg)**f** 36A · 0.0000\
−0.1834 · π

![quinoxaline, ωB97X (6,6), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_66_T1_30A.svg)**a** 30A · 2.0000\
−0.4545 · π

(b, e)

![quinoxaline, ωB97X (6,6), T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_66_T1_37A.svg)**e** 37A · 0.0000\
−0.1465 · π

![quinoxaline, ωB97X (6,6), T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_66_T1_32A.svg)**b** 32A · 2.0000\
−0.3628 · π

(c, d)

![quinoxaline, ωB97X (6,6), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_66_T1_35A.svg)**d** 35A · 0.0000\
−0.2135 · π

![quinoxaline, ωB97X (6,6), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_66_T1_34A.svg)**c** 34A · 2.0000\
−0.3555 · π

### ωB97X, (8,8)

S1, T2

SA: PPS1, OSS85 (a→e); triplet configuration T_PPS85 (a→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_88_S1.py.txt)

(a, h)

![quinoxaline, ωB97X (8,8), S1 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_S1_38A.svg)**h** 38A · 0.0000\
−0.1223 · π

![quinoxaline, ωB97X (8,8), S1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_S1_32A.svg)**a** 32A · 2.0000\
−0.3813 · σ

(b, g)

![quinoxaline, ωB97X (8,8), S1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_S1_37A.svg)**g** 37A · 0.0000\
−0.1930 · π

![quinoxaline, ωB97X (8,8), S1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_S1_30A.svg)**b** 30A · 2.0000\
−0.4620 · π

(c, f)

![quinoxaline, ωB97X (8,8), S1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_S1_36A.svg)**f** 36A · 0.0000\
−0.2235 · π

![quinoxaline, ωB97X (8,8), S1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_S1_33A.svg)**c** 33A · 2.0000\
−0.3674 · π

(d, e)

![quinoxaline, ωB97X (8,8), S1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_S1_35A.svg)**e** 35A · 0.0000\
−0.2536 · π

![quinoxaline, ωB97X (8,8), S1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_S1_34A.svg)**d** 34A · 2.0000\
−0.3580 · π

**S2**

SA: PPS1, OSS7 (c→e), OSS8 (d→f), OSS85 (a→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_88_Q7S2.py.txt)

(a, h)

![quinoxaline, ωB97X (8,8), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_Q7S2_38A.svg)**h** 38A · 0.0000\
−0.1245 · π

![quinoxaline, ωB97X (8,8), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_Q7S2_29A.svg)**a** 29A · 2.0000\
−0.4731 · π

(b, g)

![quinoxaline, ωB97X (8,8), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_Q7S2_35A.svg)**g** 35A · 0.0000\
−0.2103 · π

![quinoxaline, ωB97X (8,8), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_Q7S2_30A.svg)**b** 30A · 2.0000\
−0.4498 · π

(c, f)

![quinoxaline, ωB97X (8,8), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_Q7S2_37A.svg)**f** 37A · 0.0000\
−0.1692 · π

![quinoxaline, ωB97X (8,8), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_Q7S2_32A.svg)**c** 32A · 2.0000\
−0.3646 · π

(d, e)

![quinoxaline, ωB97X (8,8), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_Q7S2_36A.svg)**e** 36A · 0.0000\
−0.2036 · π

![quinoxaline, ωB97X (8,8), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_Q7S2_33A.svg)**d** 33A · 2.0000\
−0.3571 · π

**T1**

SA: PPS1, OSS7 (c→e), OSS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_88_T1.py.txt)

(a, h)

![quinoxaline, ωB97X (8,8), T1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_T1_38A.svg)**h** 38A · 0.0000\
−0.1249 · π

![quinoxaline, ωB97X (8,8), T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_T1_29A.svg)**a** 29A · 2.0000\
−0.4764 · π

(b, g)

![quinoxaline, ωB97X (8,8), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_T1_36A.svg)**g** 36A · 0.0000\
−0.2093 · π

![quinoxaline, ωB97X (8,8), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_T1_30A.svg)**b** 30A · 2.0000\
−0.4548 · π

(c, f)

![quinoxaline, ωB97X (8,8), T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_T1_37A.svg)**f** 37A · 0.0000\
−0.1693 · π

![quinoxaline, ωB97X (8,8), T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_T1_32A.svg)**c** 32A · 2.0000\
−0.3654 · π

(d, e)

![quinoxaline, ωB97X (8,8), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_T1_35A.svg)**e** 35A · 0.0000\
−0.2228 · π

![quinoxaline, ωB97X (8,8), T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_T1_33A.svg)**d** 33A · 2.0000\
−0.3589 · π

[← pyrrolopyrrole](https://reksstudio.github.io/main/results/quest/quest7-pyrrolopyrrole/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest7-quinoxaline) · [thienothiophene →](https://reksstudio.github.io/main/results/quest/quest7-thienothiophene/index.md)

## Linked files

[inputs/quest/quest6_quinoxaline_bh_22_S1.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_22_S1.py.txt)

[inputs/quest/quest6_quinoxaline_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_22_S2.py.txt)

[inputs/quest/quest6_quinoxaline_bh_22.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_22.py.txt)

[inputs/quest/quest6_quinoxaline_bh_44_S1.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_44_S1.py.txt)

[inputs/quest/quest6_quinoxaline_bh_44.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_44.py.txt)

[inputs/quest/quest6_quinoxaline_bh_44_T2.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_44_T2.py.txt)

[inputs/quest/quest6_quinoxaline_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_66_S2.py.txt)

[inputs/quest/quest6_quinoxaline_bh_66.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_66.py.txt)

[inputs/quest/quest6_quinoxaline_bh_88_S1.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_88_S1.py.txt)

[inputs/quest/quest6_quinoxaline_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_88_S2.py.txt)

[inputs/quest/quest6_quinoxaline_bh_88_T1.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_88_T1.py.txt)

[inputs/quest/quest6_quinoxaline_m08_22_S1.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_22_S1.py.txt)

[inputs/quest/quest6_quinoxaline_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_22_S2.py.txt)

[inputs/quest/quest6_quinoxaline_m08_22.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_22.py.txt)

[inputs/quest/quest6_quinoxaline_m08_44_S1.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_44_S1.py.txt)

[inputs/quest/quest6_quinoxaline_m08_44.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_44.py.txt)

[inputs/quest/quest6_quinoxaline_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_44_S2.py.txt)

[inputs/quest/quest6_quinoxaline_m08_44_T2.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_44_T2.py.txt)

[inputs/quest/quest6_quinoxaline_m08_66_S1.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_66_S1.py.txt)

[inputs/quest/quest6_quinoxaline_m08_66.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_66.py.txt)

[inputs/quest/quest6_quinoxaline_m08_88_S1.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_88_S1.py.txt)

[inputs/quest/quest6_quinoxaline_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_88_S2.py.txt)

[inputs/quest/quest6_quinoxaline_m08_88_T1.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_88_T1.py.txt)

[inputs/quest/quest6_quinoxaline_wb_22_S1.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_22_S1.py.txt)

[inputs/quest/quest6_quinoxaline_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_22_S2.py.txt)

[inputs/quest/quest6_quinoxaline_wb_22.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_22.py.txt)

[inputs/quest/quest6_quinoxaline_wb_44_S1.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_44_S1.py.txt)

[inputs/quest/quest6_quinoxaline_wb_44.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_44.py.txt)

[inputs/quest/quest6_quinoxaline_wb_44_T2.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_44_T2.py.txt)

[inputs/quest/quest6_quinoxaline_wb_66_S1.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_66_S1.py.txt)

[inputs/quest/quest6_quinoxaline_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_66_S2.py.txt)

[inputs/quest/quest6_quinoxaline_wb_66_T1.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_66_T1.py.txt)

[inputs/quest/quest6_quinoxaline_wb_88_S1.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_88_S1.py.txt)

[inputs/quest/quest6_quinoxaline_wb_88_Q7S2.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_88_Q7S2.py.txt)

[inputs/quest/quest6_quinoxaline_wb_88_T1.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_88_T1.py.txt)
