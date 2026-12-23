# benzoxadiazole — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest7-benzoxadiazole/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# benzoxadiazole

QUEST7: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST7.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![benzoxadiazole: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest7_benzoxadiazole.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N
* O

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>2</sub> 4.606 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 4.488 | −0.118 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s1) | 4.724 | +0.118 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **4.654** | **+0.048** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.753 | +0.147 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s1) | 4.322 | −0.284 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **4.617** | **+0.011** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.675 | +0.069 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 4.528 | −0.078 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22) | **4.592** | **−0.014** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 4.785 | +0.179 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-t1) | 4.674 | +0.068 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 4.787 | +0.181 | B<sub>2</sub> | π→π<sup>\*</sup> |

### S2 {#s2}

TBE: A<sub>1</sub> 4.911 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 5.676 | +0.765 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **4.907** | **−0.004** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.933 | +0.022 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 4.952 | +0.041 | A<sub>1</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 5.731 | +0.820 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 5.298 | +0.387 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **4.983** | **+0.072** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 5.005 | +0.094 | A<sub>1</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 5.840 | +0.929 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 5.916 | +1.005 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **5.019** | **+0.109** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 5.071 | +0.160 | A<sub>1</sub> | π→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>2</sub> 2.739 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 2.760 | +0.021 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s1) | 2.833 | +0.094 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66-t1) | **2.723** | **−0.016** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 2.756 | +0.017 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s1) | 2.961 | +0.222 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t1) | 3.053 | +0.314 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66-t1) | **2.785** | **+0.046** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 2.934 | +0.195 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 2.983 | +0.244 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 3.070 | +0.331 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66-t1) | **2.761** | **+0.022** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 2.917 | +0.178 | B<sub>2</sub> | π→π<sup>\*</sup> |

### T2 {#t2}

TBE: A<sub>1</sub> 4.084 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **4.055** | **−0.029** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 4.127 | +0.043 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.420 | +0.336 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-t2) | 4.153 | +0.069 | A<sub>1</sub> | π→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **4.090** | **+0.006** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 4.275 | +0.191 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.010 | −0.074 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-t2) | 4.264 | +0.180 | A<sub>1</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 4.216 | +0.132 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 4.459 | +0.375 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66-t2) | **4.060** | **−0.024** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 4.297 | +0.213 | A<sub>1</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N and O coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_bh_22_S1.py.txt)

(a, b)

![benzoxadiazole, BH\&HLYP (2,2), S1 T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_22_S1_32A.svg)**b** 32A · 0.0006\
−0.1629 · π

![benzoxadiazole, BH\&HLYP (2,2), S1 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_22_S1_31A.svg)**a** 31A · 1.9994\
−0.3020 · π

S2, **T2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_bh_22.py.txt)

(a, b)

![benzoxadiazole, BH\&HLYP (2,2), S2 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_22_32A.svg)**b** 32A · 0.0000\
−0.1657 · π

![benzoxadiazole, BH\&HLYP (2,2), S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_22_30A.svg)**a** 30A · 2.0000\
−0.3556 · π

### BH\&HLYP, (4,4)

S1, T1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_bh_44_S1.py.txt)

(a, d)

![benzoxadiazole, BH\&HLYP (4,4), S1 T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_44_S1_32A.svg)**d** 32A · 0.0000\
−0.1874 · π

![benzoxadiazole, BH\&HLYP (4,4), S1 T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_44_S1_30A.svg)**a** 30A · 2.0000\
−0.3569 · π

(b, c)

![benzoxadiazole, BH\&HLYP (4,4), S1 T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_44_S1_33A.svg)**c** 33A · 0.0000\
−0.0920 · π

![benzoxadiazole, BH\&HLYP (4,4), S1 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_44_S1_31A.svg)**b** 31A · 2.0000\
−0.3081 · π

**S2**, T2

SA: PPS1, OSS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_bh_44.py.txt)

(a, d)

![benzoxadiazole, BH\&HLYP (4,4), S2 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_44_32A.svg)**d** 32A · 0.0000\
−0.1811 · π

![benzoxadiazole, BH\&HLYP (4,4), S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_44_30A.svg)**a** 30A · 2.0000\
−0.3586 · π

(b, c)

![benzoxadiazole, BH\&HLYP (4,4), S2 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_44_33A.svg)**c** 33A · 0.0000\
−0.1280 · π

![benzoxadiazole, BH\&HLYP (4,4), S2 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_44_31A.svg)**b** 31A · 2.0000\
−0.3113 · π

### BH\&HLYP, (6,6)

**S1**, S2, T2

SA: PPS1, OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_bh_66.py.txt)

(a, f)

![benzoxadiazole, BH\&HLYP (6,6), S1 S2 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_66_33A.svg)**f** 33A · 0.0000\
−0.1601 · π

![benzoxadiazole, BH\&HLYP (6,6), S1 S2 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_66_28A.svg)**a** 28A · 2.0000\
−0.4043 · π

(b, e)

![benzoxadiazole, BH\&HLYP (6,6), S1 S2 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_66_34A.svg)**e** 34A · 0.0000\
−0.1457 · π

![benzoxadiazole, BH\&HLYP (6,6), S1 S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_66_30A.svg)**b** 30A · 2.0000\
−0.3656 · π

(c, d)

![benzoxadiazole, BH\&HLYP (6,6), S1 S2 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_66_32A.svg)**d** 32A · 0.0008\
−0.1961 · π

![benzoxadiazole, BH\&HLYP (6,6), S1 S2 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_66_31A.svg)**c** 31A · 1.9992\
−0.3192 · π

**T1**

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_bh_66_T1.py.txt)

(a, f)

![benzoxadiazole, BH\&HLYP (6,6), T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_66_T1_33A.svg)**f** 33A · 0.0000\
−0.0915 · π

![benzoxadiazole, BH\&HLYP (6,6), T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_66_T1_29A.svg)**a** 29A · 2.0000\
−0.3995 · π

(b, e)

![benzoxadiazole, BH\&HLYP (6,6), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_66_T1_34A.svg)**e** 34A · 0.0000\
−0.0777 · π

![benzoxadiazole, BH\&HLYP (6,6), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_66_T1_30A.svg)**b** 30A · 2.0000\
−0.3541 · π

(c, d)

![benzoxadiazole, BH\&HLYP (6,6), T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_66_T1_32A.svg)**d** 32A · 0.0007\
−0.1693 · π

![benzoxadiazole, BH\&HLYP (6,6), T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_66_T1_31A.svg)**c** 31A · 1.9993\
−0.3051 · π

### BH\&HLYP, (8,8)

S1

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configuration T_PPS7 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_bh_88.py.txt)

(a, h)

![benzoxadiazole, BH\&HLYP (8,8), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_88_35A.svg)**h** 35A · 0.0000\
−0.0227 · π<sup>f</sup>

![benzoxadiazole, BH\&HLYP (8,8), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_88_26A.svg)**a** 26A · 2.0000\
−0.4686 · π

(b, g)

![benzoxadiazole, BH\&HLYP (8,8), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_88_33A.svg)**g** 33A · 0.0000\
−0.1202 · π

![benzoxadiazole, BH\&HLYP (8,8), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_88_29A.svg)**b** 29A · 2.0000\
−0.4124 · π

(c, f)

![benzoxadiazole, BH\&HLYP (8,8), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_88_34A.svg)**f** 34A · 0.0000\
−0.1054 · π

![benzoxadiazole, BH\&HLYP (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_88_30A.svg)**c** 30A · 2.0000\
−0.3689 · π

(d, e)

![benzoxadiazole, BH\&HLYP (8,8), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_88_32A.svg)**e** 32A · 0.0006\
−0.1808 · π

![benzoxadiazole, BH\&HLYP (8,8), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_88_31A.svg)**d** 31A · 1.9994\
−0.3147 · π

S2, T1

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_bh_88_S2.py.txt)

(a, h)

![benzoxadiazole, BH\&HLYP (8,8), S2 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_88_S2_35A.svg)**h** 35A · 0.0000\
−0.0227 · π<sup>f</sup>

![benzoxadiazole, BH\&HLYP (8,8), S2 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_88_S2_26A.svg)**a** 26A · 2.0000\
−0.4696 · π

(b, g)

![benzoxadiazole, BH\&HLYP (8,8), S2 T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_88_S2_33A.svg)**g** 33A · 0.0000\
−0.1202 · π

![benzoxadiazole, BH\&HLYP (8,8), S2 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_88_S2_29A.svg)**b** 29A · 2.0000\
−0.4141 · π

(c, f)

![benzoxadiazole, BH\&HLYP (8,8), S2 T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_88_S2_34A.svg)**f** 34A · 0.0000\
−0.1058 · π

![benzoxadiazole, BH\&HLYP (8,8), S2 T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_88_S2_30A.svg)**c** 30A · 2.0000\
−0.3684 · π

(d, e)

![benzoxadiazole, BH\&HLYP (8,8), S2 T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_88_S2_32A.svg)**e** 32A · 0.0007\
−0.1791 · π

![benzoxadiazole, BH\&HLYP (8,8), S2 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_88_S2_31A.svg)**d** 31A · 1.9993\
−0.3164 · π

T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS7 (c→e), T_PPS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_bh_88_T2.py.txt)

(a, h)

![benzoxadiazole, BH\&HLYP (8,8), T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_88_T2_35A.svg)**h** 35A · 0.0000\
−0.0220 · π<sup>f</sup>

![benzoxadiazole, BH\&HLYP (8,8), T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_88_T2_26A.svg)**a** 26A · 2.0000\
−0.4672 · π

(b, g)

![benzoxadiazole, BH\&HLYP (8,8), T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_88_T2_33A.svg)**g** 33A · 0.0000\
−0.1211 · π

![benzoxadiazole, BH\&HLYP (8,8), T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_88_T2_29A.svg)**b** 29A · 2.0000\
−0.4114 · π

(c, f)

![benzoxadiazole, BH\&HLYP (8,8), T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_88_T2_34A.svg)**f** 34A · 0.0000\
−0.1000 · π

![benzoxadiazole, BH\&HLYP (8,8), T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_88_T2_30A.svg)**c** 30A · 2.0000\
−0.3664 · π

(d, e)

![benzoxadiazole, BH\&HLYP (8,8), T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_88_T2_32A.svg)**e** 32A · 0.0005\
−0.1813 · π

![benzoxadiazole, BH\&HLYP (8,8), T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/bh_88_T2_31A.svg)**d** 31A · 1.9995\
−0.3153 · π

### M08-SO, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_m08_22_S1.py.txt)

(a, b)

![benzoxadiazole, M08-SO (2,2), S1 T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_22_S1_32A.svg)**b** 32A · 0.0001\
−0.1789 · π

![benzoxadiazole, M08-SO (2,2), S1 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_22_S1_31A.svg)**a** 31A · 1.9999\
−0.3163 · π

S2, **T2**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_m08_22.py.txt)

(a, b)

![benzoxadiazole, M08-SO (2,2), S2 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_22_32A.svg)**b** 32A · 0.0000\
−0.1874 · π

![benzoxadiazole, M08-SO (2,2), S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_22_30A.svg)**a** 30A · 2.0000\
−0.3763 · π

### M08-SO, (4,4)

**S1**, S2, T2

SA: PPS1, OSS1 (a→d), OSS2 (b→c); triplet configuration T_PPS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_m08_44.py.txt)

(a, d)

![benzoxadiazole, M08-SO (4,4), S1 S2 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_44_32A.svg)**d** 32A · 0.0000\
−0.1948 · π

![benzoxadiazole, M08-SO (4,4), S1 S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_44_30A.svg)**a** 30A · 2.0000\
−0.3709 · π

(b, c)

![benzoxadiazole, M08-SO (4,4), S1 S2 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_44_33A.svg)**c** 33A · 0.0000\
−0.0964 · π

![benzoxadiazole, M08-SO (4,4), S1 S2 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_44_31A.svg)**b** 31A · 2.0000\
−0.3201 · π

T1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_m08_44_T1.py.txt)

(a, d)

![benzoxadiazole, M08-SO (4,4), T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_44_T1_32A.svg)**d** 32A · 0.0000\
−0.1974 · π

![benzoxadiazole, M08-SO (4,4), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_44_T1_30A.svg)**a** 30A · 2.0000\
−0.3694 · π

(b, c)

![benzoxadiazole, M08-SO (4,4), T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_44_T1_33A.svg)**c** 33A · 0.0000\
−0.1096 · π

![benzoxadiazole, M08-SO (4,4), T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_44_T1_31A.svg)**b** 31A · 2.0000\
−0.3218 · π

### M08-SO, (6,6)

S1, **S2**, T2

SA: PPS1, OSS2 (b→e), OSS7 (a→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_m08_66.py.txt)

(a, f)

![benzoxadiazole, M08-SO (6,6), S1 S2 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_66_34A.svg)**f** 34A · 0.0000\
−0.1632 · π

![benzoxadiazole, M08-SO (6,6), S1 S2 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_66_25A.svg)**a** 25A · 2.0000\
−0.4777 · π

(b, e)

![benzoxadiazole, M08-SO (6,6), S1 S2 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_66_32A.svg)**e** 32A · 0.0000\
−0.1957 · π

![benzoxadiazole, M08-SO (6,6), S1 S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_66_30A.svg)**b** 30A · 2.0000\
−0.3737 · π

(c, d)

![benzoxadiazole, M08-SO (6,6), S1 S2 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_66_33A.svg)**d** 33A · 0.0000\
−0.1697 · π

![benzoxadiazole, M08-SO (6,6), S1 S2 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_66_31A.svg)**c** 31A · 2.0000\
−0.3262 · π

**T1**

SA: PPS1, OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_m08_66_T1.py.txt)

(a, f)

![benzoxadiazole, M08-SO (6,6), T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_66_T1_33A.svg)**f** 33A · 0.0000\
−0.1698 · π

![benzoxadiazole, M08-SO (6,6), T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_66_T1_27A.svg)**a** 27A · 2.0000\
−0.4171 · π

(b, e)

![benzoxadiazole, M08-SO (6,6), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_66_T1_34A.svg)**e** 34A · 0.0000\
−0.1574 · π

![benzoxadiazole, M08-SO (6,6), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_66_T1_30A.svg)**b** 30A · 2.0000\
−0.3794 · π

(c, d)

![benzoxadiazole, M08-SO (6,6), T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_66_T1_32A.svg)**d** 32A · 0.0001\
−0.2082 · π

![benzoxadiazole, M08-SO (6,6), T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_66_T1_31A.svg)**c** 31A · 1.9999\
−0.3315 · π

### M08-SO, (8,8)

S1, S2, T1

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_m08_88.py.txt)

(a, h)

![benzoxadiazole, M08-SO (8,8), S1 S2 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_88_36A.svg)**h** 36A · 0.0000\
−0.0356 · π<sup>f</sup>

![benzoxadiazole, M08-SO (8,8), S1 S2 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_88_26A.svg)**a** 26A · 2.0000\
−0.4821 · π

(b, g)

![benzoxadiazole, M08-SO (8,8), S1 S2 T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_88_33A.svg)**g** 33A · 0.0000\
−0.1374 · π

![benzoxadiazole, M08-SO (8,8), S1 S2 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_88_29A.svg)**b** 29A · 2.0000\
−0.4274 · π

(c, f)

![benzoxadiazole, M08-SO (8,8), S1 S2 T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_88_34A.svg)**f** 34A · 0.0000\
−0.1233 · π

![benzoxadiazole, M08-SO (8,8), S1 S2 T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_88_30A.svg)**c** 30A · 2.0000\
−0.3819 · π

(d, e)

![benzoxadiazole, M08-SO (8,8), S1 S2 T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_88_32A.svg)**e** 32A · 0.0001\
−0.1949 · π

![benzoxadiazole, M08-SO (8,8), S1 S2 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_88_31A.svg)**d** 31A · 1.9999\
−0.3303 · π

T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS7 (c→e), T_PPS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_m08_88_T2.py.txt)

(a, h)

![benzoxadiazole, M08-SO (8,8), T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_88_T2_36A.svg)**h** 36A · 0.0000\
−0.0379 · π<sup>f</sup>

![benzoxadiazole, M08-SO (8,8), T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_88_T2_26A.svg)**a** 26A · 2.0000\
−0.4804 · π

(b, g)

![benzoxadiazole, M08-SO (8,8), T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_88_T2_33A.svg)**g** 33A · 0.0000\
−0.1389 · π

![benzoxadiazole, M08-SO (8,8), T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_88_T2_29A.svg)**b** 29A · 2.0000\
−0.4254 · π

(c, f)

![benzoxadiazole, M08-SO (8,8), T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_88_T2_34A.svg)**f** 34A · 0.0000\
−0.1157 · π

![benzoxadiazole, M08-SO (8,8), T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_88_T2_30A.svg)**c** 30A · 2.0000\
−0.3801 · π

(d, e)

![benzoxadiazole, M08-SO (8,8), T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_88_T2_32A.svg)**e** 32A · 0.0001\
−0.1964 · π

![benzoxadiazole, M08-SO (8,8), T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/m08_88_T2_31A.svg)**d** 31A · 1.9999\
−0.3294 · π

### ωB97X, (2,2)

**S1**, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_wb_22.py.txt)

(a, b)

![benzoxadiazole, ωB97X (2,2), S1 T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_22_32A.svg)**b** 32A · 0.0003\
−0.2040 · π

![benzoxadiazole, ωB97X (2,2), S1 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_22_31A.svg)**a** 31A · 1.9997\
−0.3495 · π

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_wb_22_S2.py.txt)

(a, b)

![benzoxadiazole, ωB97X (2,2), S2 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_22_S2_32A.svg)**b** 32A · 0.0000\
−0.2039 · π

![benzoxadiazole, ωB97X (2,2), S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_22_S2_30A.svg)**a** 30A · 2.0000\
−0.4020 · π

### ωB97X, (4,4)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_wb_44.py.txt)

(a, d)

![benzoxadiazole, ωB97X (4,4), S1 S2 T1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_44_32A.svg)**d** 32A · 0.0000\
−0.2259 · π

![benzoxadiazole, ωB97X (4,4), S1 S2 T1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_44_30A.svg)**a** 30A · 2.0000\
−0.4014 · π

(b, c)

![benzoxadiazole, ωB97X (4,4), S1 S2 T1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_44_33A.svg)**c** 33A · 0.0000\
−0.1378 · π

![benzoxadiazole, ωB97X (4,4), S1 S2 T1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_44_31A.svg)**b** 31A · 2.0000\
−0.3543 · π

### ωB97X, (6,6)

S1, **T1**

SA: PPS1, OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_wb_66_T1.py.txt)

(a, f)

![benzoxadiazole, ωB97X (6,6), S1 T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_66_T1_33A.svg)**f** 33A · 0.0000\
−0.1990 · π

![benzoxadiazole, ωB97X (6,6), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_66_T1_27A.svg)**a** 27A · 2.0000\
−0.4518 · π

(b, e)

![benzoxadiazole, ωB97X (6,6), S1 T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_66_T1_34A.svg)**e** 34A · 0.0000\
−0.1855 · π

![benzoxadiazole, ωB97X (6,6), S1 T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_66_T1_30A.svg)**b** 30A · 2.0000\
−0.4123 · π

(c, d)

![benzoxadiazole, ωB97X (6,6), S1 T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_66_T1_32A.svg)**d** 32A · 0.0003\
−0.2360 · π

![benzoxadiazole, ωB97X (6,6), S1 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_66_T1_31A.svg)**c** 31A · 1.9997\
−0.3650 · π

**S2**

SA: PPS1, OSS2 (b→e), OSS7 (a→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_wb_66.py.txt)

(a, f)

![benzoxadiazole, ωB97X (6,6), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_66_34A.svg)**f** 34A · 0.0000\
−0.1935 · π

![benzoxadiazole, ωB97X (6,6), S2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_66_25A.svg)**a** 25A · 2.0000\
−0.5131 · π

(b, e)

![benzoxadiazole, ωB97X (6,6), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_66_32A.svg)**e** 32A · 0.0000\
−0.2244 · π

![benzoxadiazole, ωB97X (6,6), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_66_30A.svg)**b** 30A · 2.0000\
−0.4059 · π

(c, d)

![benzoxadiazole, ωB97X (6,6), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_66_33A.svg)**d** 33A · 0.0000\
−0.1987 · π

![benzoxadiazole, ωB97X (6,6), S2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_66_31A.svg)**c** 31A · 2.0000\
−0.3590 · π

**T2**

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_wb_66_T2.py.txt)

(a, f)

![benzoxadiazole, ωB97X (6,6), T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_66_T2_34A.svg)**f** 34A · 0.0000\
−0.1953 · π

![benzoxadiazole, ωB97X (6,6), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_66_T2_24A.svg)**a** 24A · 2.0000\
−0.5168 · π

(b, e)

![benzoxadiazole, ωB97X (6,6), T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_66_T2_32A.svg)**e** 32A · 0.0000\
−0.2390 · π

![benzoxadiazole, ωB97X (6,6), T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_66_T2_30A.svg)**b** 30A · 2.0000\
−0.4104 · π

(c, d)

![benzoxadiazole, ωB97X (6,6), T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_66_T2_33A.svg)**d** 33A · 0.0000\
−0.1996 · π

![benzoxadiazole, ωB97X (6,6), T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_66_T2_31A.svg)**c** 31A · 2.0000\
−0.3624 · π

### ωB97X, (8,8)

S1, T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS7 (c→e), T_PPS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_wb_88.py.txt)

(a, h)

![benzoxadiazole, ωB97X (8,8), S1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_88_35A.svg)**h** 35A · 0.0000\
−0.0374 · π<sup>f</sup>

![benzoxadiazole, ωB97X (8,8), S1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_88_25A.svg)**a** 25A · 2.0000\
−0.5152 · π

(b, g)

![benzoxadiazole, ωB97X (8,8), S1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_88_33A.svg)**g** 33A · 0.0000\
−0.1635 · π

![benzoxadiazole, ωB97X (8,8), S1 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_88_28A.svg)**b** 28A · 2.0000\
−0.4589 · π

(c, f)

![benzoxadiazole, ωB97X (8,8), S1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_88_34A.svg)**f** 34A · 0.0000\
−0.1427 · π

![benzoxadiazole, ωB97X (8,8), S1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_88_30A.svg)**c** 30A · 2.0000\
−0.4102 · π

(d, e)

![benzoxadiazole, ωB97X (8,8), S1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_88_32A.svg)**e** 32A · 0.0002\
−0.2224 · π

![benzoxadiazole, ωB97X (8,8), S1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_88_31A.svg)**d** 31A · 1.9998\
−0.3608 · π

S2, T1

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_wb_88_S2.py.txt)

(a, h)

![benzoxadiazole, ωB97X (8,8), S2 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_88_S2_35A.svg)**h** 35A · 0.0000\
−0.0386 · π<sup>f</sup>

![benzoxadiazole, ωB97X (8,8), S2 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_88_S2_25A.svg)**a** 25A · 2.0000\
−0.5168 · π

(b, g)

![benzoxadiazole, ωB97X (8,8), S2 T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_88_S2_33A.svg)**g** 33A · 0.0000\
−0.1628 · π

![benzoxadiazole, ωB97X (8,8), S2 T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_88_S2_28A.svg)**b** 28A · 2.0000\
−0.4617 · π

(c, f)

![benzoxadiazole, ωB97X (8,8), S2 T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_88_S2_34A.svg)**f** 34A · 0.0000\
−0.1482 · π

![benzoxadiazole, ωB97X (8,8), S2 T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_88_S2_30A.svg)**c** 30A · 2.0000\
−0.4132 · π

(d, e)

![benzoxadiazole, ωB97X (8,8), S2 T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_88_S2_32A.svg)**e** 32A · 0.0003\
−0.2209 · π

![benzoxadiazole, ωB97X (8,8), S2 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_benzoxadiazole/wb_88_S2_31A.svg)**d** 31A · 1.9997\
−0.3616 · π

[← benzothiadiazole (QUEST7)](https://reksstudio.github.io/main/results/quest/quest7-benzothiadiazole/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest7-benzoxadiazole) · [diketopyrrolopyrrole →](https://reksstudio.github.io/main/results/quest/quest7-diketopyrrolopyrrole/index.md)

## Linked files

[inputs/quest/quest7_benzoxadiazole_bh_22_S1.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_bh_22_S1.py.txt)

[inputs/quest/quest7_benzoxadiazole_bh_22.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_bh_22.py.txt)

[inputs/quest/quest7_benzoxadiazole_bh_44_S1.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_bh_44_S1.py.txt)

[inputs/quest/quest7_benzoxadiazole_bh_44.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_bh_44.py.txt)

[inputs/quest/quest7_benzoxadiazole_bh_66.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_bh_66.py.txt)

[inputs/quest/quest7_benzoxadiazole_bh_66_T1.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_bh_66_T1.py.txt)

[inputs/quest/quest7_benzoxadiazole_bh_88.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_bh_88.py.txt)

[inputs/quest/quest7_benzoxadiazole_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_bh_88_S2.py.txt)

[inputs/quest/quest7_benzoxadiazole_bh_88_T2.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_bh_88_T2.py.txt)

[inputs/quest/quest7_benzoxadiazole_m08_22_S1.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_m08_22_S1.py.txt)

[inputs/quest/quest7_benzoxadiazole_m08_22.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_m08_22.py.txt)

[inputs/quest/quest7_benzoxadiazole_m08_44.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_m08_44.py.txt)

[inputs/quest/quest7_benzoxadiazole_m08_44_T1.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_m08_44_T1.py.txt)

[inputs/quest/quest7_benzoxadiazole_m08_66.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_m08_66.py.txt)

[inputs/quest/quest7_benzoxadiazole_m08_66_T1.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_m08_66_T1.py.txt)

[inputs/quest/quest7_benzoxadiazole_m08_88.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_m08_88.py.txt)

[inputs/quest/quest7_benzoxadiazole_m08_88_T2.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_m08_88_T2.py.txt)

[inputs/quest/quest7_benzoxadiazole_wb_22.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_wb_22.py.txt)

[inputs/quest/quest7_benzoxadiazole_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_wb_22_S2.py.txt)

[inputs/quest/quest7_benzoxadiazole_wb_44.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_wb_44.py.txt)

[inputs/quest/quest7_benzoxadiazole_wb_66_T1.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_wb_66_T1.py.txt)

[inputs/quest/quest7_benzoxadiazole_wb_66.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_wb_66.py.txt)

[inputs/quest/quest7_benzoxadiazole_wb_66_T2.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_wb_66_T2.py.txt)

[inputs/quest/quest7_benzoxadiazole_wb_88.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_wb_88.py.txt)

[inputs/quest/quest7_benzoxadiazole_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest7_benzoxadiazole_wb_88_S2.py.txt)
