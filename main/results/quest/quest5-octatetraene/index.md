# octatetraene — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest5-octatetraene/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# octatetraene

QUEST5: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST5.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![octatetraene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_octatetraene.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>u</sub> 4.78 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 4.162 | −0.618 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 4.214 | −0.566 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.308 | −0.472 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88) | **4.728** | **−0.052** | B<sub>u</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 4.024 | −0.756 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 4.089 | −0.691 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.161 | −0.619 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88) | **4.472** | **−0.308** | B<sub>u</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 4.565 | −0.215 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s1) | 4.620 | −0.160 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.663 | −0.117 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88) | **4.764** | **−0.016** | B<sub>u</sub> | π→π<sup>\*</sup> |

### S2 {#s2}

TBE: A<sub>g</sub> 4.90 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 6.010 | +1.110 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s2) | 4.971 | +0.071 | A<sub>g</sub> | 2(π→π<sup>\*</sup>) |
| | [**(6,6)**](#bh-66) | **4.954** | **+0.053** | A<sub>g</sub> | 2(π→π<sup>\*</sup>) |
| | [(8,8)](#bh-88-s2) | 4.762 | −0.138 | A<sub>g</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 5.899 | +0.999 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 4.936 | +0.036 | A<sub>g</sub> | 2(π→π<sup>\*</sup>) |
| | [**(6,6)**](#m08-66) | **4.903** | **+0.003** | A<sub>g</sub> | 2(π→π<sup>\*</sup>) |
| | [(8,8)](#m08-88) | 4.736 | −0.165 | A<sub>g</sub> | 2(π→π<sup>\*</sup>) |
| ωB97X | [(2,2)](#wb-22-s2) | 6.467 | +1.567 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **4.971** | **+0.071** | A<sub>g</sub> | 2(π→π<sup>\*</sup>) |
| | [(6,6)](#wb-66) | 4.986 | +0.086 | A<sub>g</sub> | 2(π→π<sup>\*</sup>) |
| | [(8,8)](#wb-88-s2) | 4.775 | −0.125 | A<sub>g</sub> | 2(π→π<sup>\*</sup>) |

### T1 {#t1}

TBE: B<sub>u</sub> 2.36 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 2.576 | +0.216 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 2.445 | +0.085 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 2.423 | +0.063 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88-t1) | **2.316** | **−0.044** | B<sub>u</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 2.702 | +0.342 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t1) | 2.571 | +0.211 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 2.535 | +0.175 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88-t1) | **2.422** | **+0.062** | B<sub>u</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 2.778 | +0.418 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s1) | 2.708 | +0.348 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 2.629 | +0.269 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88-t1) | **2.451** | **+0.091** | B<sub>u</sub> | π→π<sup>\*</sup> |

### T2 {#t2}

TBE: A<sub>g</sub> 3.73 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 4.740 | +1.010 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s2) | 3.777 | +0.047 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.794 | +0.064 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88-t2) | **3.721** | **−0.009** | A<sub>g</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 4.855 | +1.125 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 3.886 | +0.156 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 3.872 | +0.142 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88) | **3.681** | **−0.049** | A<sub>g</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 5.181 | +1.451 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 4.191 | +0.461 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.284 | +0.554 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88-t1) | **4.006** | **+0.276** | A<sub>g</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_bh_22.py.txt)

(a, b)

![octatetraene, BH\&HLYP (2,2), S1 T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_22_30A.svg)**b** 30A · 0.0007\
−0.1185 · π

![octatetraene, BH\&HLYP (2,2), S1 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_22_29A.svg)**a** 29A · 1.9993\
−0.2444 · π

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_bh_22_S2.py.txt)

(a, b)

![octatetraene, BH\&HLYP (2,2), S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_22_S2_30A.svg)**b** 30A · 0.0000\
−0.1175 · π

![octatetraene, BH\&HLYP (2,2), S2 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_22_S2_28A.svg)**a** 28A · 2.0000\
−0.3210 · π

### BH\&HLYP, (4,4)

S1, T1

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_bh_44.py.txt)

(a, d)

![octatetraene, BH\&HLYP (4,4), S1 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_44_31A.svg)**d** 31A · 0.0000\
−0.0470 · π

![octatetraene, BH\&HLYP (4,4), S1 T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_44_28A.svg)**a** 28A · 2.0000\
−0.3181 · π

(b, c)

![octatetraene, BH\&HLYP (4,4), S1 T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_44_30A.svg)**c** 30A · 0.0004\
−0.1215 · π

![octatetraene, BH\&HLYP (4,4), S1 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_44_29A.svg)**b** 29A · 1.9996\
−0.2443 · π

S2, T2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_bh_44_S2.py.txt)

(a, d)

![octatetraene, BH\&HLYP (4,4), S2 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_44_S2_31A.svg)**d** 31A · 0.0000\
−0.0618 · π

![octatetraene, BH\&HLYP (4,4), S2 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_44_S2_28A.svg)**a** 28A · 2.0000\
−0.3202 · π

(b, c)

![octatetraene, BH\&HLYP (4,4), S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_44_S2_30A.svg)**c** 30A · 0.0002\
−0.1401 · π

![octatetraene, BH\&HLYP (4,4), S2 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_44_S2_29A.svg)**b** 29A · 1.9998\
−0.2489 · π

### BH\&HLYP, (6,6)

S1, **S2**, T1, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_bh_66.py.txt)

(a, f)

![octatetraene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_66_32A.svg)**f** 32A · 0.0000\
−0.0303 · π

![octatetraene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_66_27A.svg)**a** 27A · 2.0000\
−0.3816 · π

(b, e)

![octatetraene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_66_31A.svg)**e** 31A · 0.0000\
−0.0627 · π

![octatetraene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_66_28A.svg)**b** 28A · 2.0000\
−0.3229 · π

(c, d)

![octatetraene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_66_30A.svg)**d** 30A · 0.0004\
−0.1249 · π

![octatetraene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_66_29A.svg)**c** 29A · 1.9996\
−0.2501 · π

### BH\&HLYP, (8,8)

**S1**

SA: PPS1, OSS8 (d→f); triplet configuration T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_bh_88.py.txt)

(a, h)

![octatetraene, BH\&HLYP (8,8), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_32A.svg)**h** 32A · 0.0000\
−0.1042 · π

![octatetraene, BH\&HLYP (8,8), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_26A.svg)**a** 26A · 2.0000\
−0.4173 · π

(b, g)

![octatetraene, BH\&HLYP (8,8), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_31A.svg)**g** 31A · 0.0000\
−0.1251 · π

![octatetraene, BH\&HLYP (8,8), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_27A.svg)**b** 27A · 2.0000\
−0.3844 · π

(c, f)

![octatetraene, BH\&HLYP (8,8), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_33A.svg)**f** 33A · 0.0000\
−0.0945 · π

![octatetraene, BH\&HLYP (8,8), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_28A.svg)**c** 28A · 2.0000\
−0.3338 · π

(d, e)

![octatetraene, BH\&HLYP (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_30A.svg)**e** 30A · 0.0037\
−0.1997 · π

![octatetraene, BH\&HLYP (8,8), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_29A.svg)**d** 29A · 1.9963\
−0.2685 · π

S2

SA: PPS1, OSS7 (c→e); triplet configuration T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_bh_88_S2.py.txt)

(a, h)

![octatetraene, BH\&HLYP (8,8), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_S2_33A.svg)**h** 33A · 0.0000\
−0.1089 · π

![octatetraene, BH\&HLYP (8,8), S2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_S2_25A.svg)**a** 25A · 2.0000\
−0.4194 · π

(b, g)

![octatetraene, BH\&HLYP (8,8), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_S2_32A.svg)**g** 32A · 0.0000\
−0.1220 · π

![octatetraene, BH\&HLYP (8,8), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_S2_27A.svg)**b** 27A · 2.0000\
−0.3827 · π

(c, f)

![octatetraene, BH\&HLYP (8,8), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_S2_30A.svg)**f** 30A · 0.0000\
−0.1715 · π

![octatetraene, BH\&HLYP (8,8), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_S2_28A.svg)**c** 28A · 2.0000\
−0.3285 · π

(d, e)

![octatetraene, BH\&HLYP (8,8), S2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_S2_31A.svg)**e** 31A · 0.0034\
−0.1642 · π

![octatetraene, BH\&HLYP (8,8), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_S2_29A.svg)**d** 29A · 1.9966\
−0.2615 · π

**T1**

SA: PPS1, OSS7 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_bh_88_T1.py.txt)

(a, h)

![octatetraene, BH\&HLYP (8,8), T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_T1_33A.svg)**h** 33A · 0.0000\
−0.1084 · π

![octatetraene, BH\&HLYP (8,8), T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_T1_25A.svg)**a** 25A · 2.0000\
−0.4241 · π

(b, g)

![octatetraene, BH\&HLYP (8,8), T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_T1_32A.svg)**g** 32A · 0.0000\
−0.1211 · π

![octatetraene, BH\&HLYP (8,8), T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_T1_27A.svg)**b** 27A · 2.0000\
−0.3888 · π

(c, f)

![octatetraene, BH\&HLYP (8,8), T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_T1_31A.svg)**f** 31A · 0.0000\
−0.1709 · π

![octatetraene, BH\&HLYP (8,8), T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_T1_28A.svg)**c** 28A · 2.0000\
−0.3370 · π

(d, e)

![octatetraene, BH\&HLYP (8,8), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_T1_30A.svg)**e** 30A · 0.0012\
−0.1713 · π

![octatetraene, BH\&HLYP (8,8), T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_T1_29A.svg)**d** 29A · 1.9988\
−0.2577 · π

**T2**

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configuration T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_bh_88_T2.py.txt)

(a, h)

![octatetraene, BH\&HLYP (8,8), T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_T2_32A.svg)**h** 32A · 0.0000\
−0.0536 · π<sup>f</sup>

![octatetraene, BH\&HLYP (8,8), T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_T2_26A.svg)**a** 26A · 2.0000\
−0.4128 · π

(b, g)

![octatetraene, BH\&HLYP (8,8), T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_T2_33A.svg)**g** 33A · 0.0000\
−0.0412 · π

![octatetraene, BH\&HLYP (8,8), T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_T2_27A.svg)**b** 27A · 2.0000\
−0.3810 · π

(c, f)

![octatetraene, BH\&HLYP (8,8), T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_T2_31A.svg)**f** 31A · 0.0000\
−0.0744 · π

![octatetraene, BH\&HLYP (8,8), T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_T2_28A.svg)**c** 28A · 2.0000\
−0.3296 · π

(d, e)

![octatetraene, BH\&HLYP (8,8), T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_T2_30A.svg)**e** 30A · 0.0009\
−0.1308 · π

![octatetraene, BH\&HLYP (8,8), T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/bh_88_T2_29A.svg)**d** 29A · 1.9991\
−0.2532 · π

### M08-SO, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_m08_22.py.txt)

(a, b)

![octatetraene, M08-SO (2,2), S1 T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_22_30A.svg)**b** 30A · 0.0002\
−0.1358 · π

![octatetraene, M08-SO (2,2), S1 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_22_29A.svg)**a** 29A · 1.9998\
−0.2608 · π

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_m08_22_S2.py.txt)

(a, b)

![octatetraene, M08-SO (2,2), S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_22_S2_30A.svg)**b** 30A · 0.0000\
−0.1349 · π

![octatetraene, M08-SO (2,2), S2 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_22_S2_28A.svg)**a** 28A · 2.0000\
−0.3368 · π

### M08-SO, (4,4)

S1, S2, T2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_m08_44.py.txt)

(a, d)

![octatetraene, M08-SO (4,4), S1 S2 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_44_31A.svg)**d** 31A · 0.0000\
−0.0799 · π

![octatetraene, M08-SO (4,4), S1 S2 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_44_28A.svg)**a** 28A · 2.0000\
−0.3357 · π

(b, c)

![octatetraene, M08-SO (4,4), S1 S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_44_30A.svg)**c** 30A · 0.0001\
−0.1561 · π

![octatetraene, M08-SO (4,4), S1 S2 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_44_29A.svg)**b** 29A · 1.9999\
−0.2646 · π

T1

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_m08_44_T1.py.txt)

(a, d)

![octatetraene, M08-SO (4,4), T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_44_T1_31A.svg)**d** 31A · 0.0000\
−0.0654 · π

![octatetraene, M08-SO (4,4), T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_44_T1_28A.svg)**a** 28A · 2.0000\
−0.3335 · π

(b, c)

![octatetraene, M08-SO (4,4), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_44_T1_30A.svg)**c** 30A · 0.0001\
−0.1397 · π

![octatetraene, M08-SO (4,4), T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_44_T1_29A.svg)**b** 29A · 1.9999\
−0.2603 · π

### M08-SO, (6,6)

S1, **S2**, T1, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_m08_66.py.txt)

(a, f)

![octatetraene, M08-SO (6,6), S1 S2 T1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_66_32A.svg)**f** 32A · 0.0000\
−0.0467 · π

![octatetraene, M08-SO (6,6), S1 S2 T1 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_66_27A.svg)**a** 27A · 2.0000\
−0.3953 · π

(b, e)

![octatetraene, M08-SO (6,6), S1 S2 T1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_66_31A.svg)**e** 31A · 0.0000\
−0.0798 · π

![octatetraene, M08-SO (6,6), S1 S2 T1 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_66_28A.svg)**b** 28A · 2.0000\
−0.3374 · π

(c, d)

![octatetraene, M08-SO (6,6), S1 S2 T1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_66_30A.svg)**d** 30A · 0.0001\
−0.1430 · π

![octatetraene, M08-SO (6,6), S1 S2 T1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_66_29A.svg)**c** 29A · 1.9999\
−0.2658 · π

### M08-SO, (8,8)

**S1**, S2, **T2**

SA: PPS1, OSS8 (d→f); triplet configuration T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_m08_88.py.txt)

(a, h)

![octatetraene, M08-SO (8,8), S1 S2 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_88_32A.svg)**h** 32A · 0.0000\
−0.1199 · π

![octatetraene, M08-SO (8,8), S1 S2 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_88_24A.svg)**a** 24A · 2.0000\
−0.4309 · π

(b, g)

![octatetraene, M08-SO (8,8), S1 S2 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_88_31A.svg)**g** 31A · 0.0000\
−0.1371 · π

![octatetraene, M08-SO (8,8), S1 S2 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_88_27A.svg)**b** 27A · 2.0000\
−0.3990 · π

(c, f)

![octatetraene, M08-SO (8,8), S1 S2 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_88_33A.svg)**f** 33A · 0.0000\
−0.1083 · π

![octatetraene, M08-SO (8,8), S1 S2 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_88_28A.svg)**c** 28A · 2.0000\
−0.3478 · π

(d, e)

![octatetraene, M08-SO (8,8), S1 S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_88_30A.svg)**e** 30A · 0.0008\
−0.2105 · π

![octatetraene, M08-SO (8,8), S1 S2 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_88_29A.svg)**d** 29A · 1.9992\
−0.2823 · π

**T1**

SA: PPS1, OSS7 (c→e); triplet configurations T_PPS4 (d→e), T_PPS7 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_m08_88_T1.py.txt)

(a, h)

![octatetraene, M08-SO (8,8), T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_88_T1_33A.svg)**h** 33A · 0.0000\
−0.1254 · π

![octatetraene, M08-SO (8,8), T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_88_T1_24A.svg)**a** 24A · 2.0000\
−0.4303 · π

(b, g)

![octatetraene, M08-SO (8,8), T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_88_T1_32A.svg)**g** 32A · 0.0000\
−0.1343 · π

![octatetraene, M08-SO (8,8), T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_88_T1_27A.svg)**b** 27A · 2.0000\
−0.3943 · π

(c, f)

![octatetraene, M08-SO (8,8), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_88_T1_30A.svg)**f** 30A · 0.0000\
−0.1796 · π

![octatetraene, M08-SO (8,8), T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_88_T1_28A.svg)**c** 28A · 2.0000\
−0.3460 · π

(d, e)

![octatetraene, M08-SO (8,8), T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_88_T1_31A.svg)**e** 31A · 0.0006\
−0.1717 · π

![octatetraene, M08-SO (8,8), T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/m08_88_T1_29A.svg)**d** 29A · 1.9994\
−0.2691 · π

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_wb_22.py.txt)

(a, b)

![octatetraene, ωB97X (2,2), S1 T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_22_30A.svg)**b** 30A · 0.0009\
−0.1559 · π

![octatetraene, ωB97X (2,2), S1 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_22_29A.svg)**a** 29A · 1.9991\
−0.2930 · π

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_wb_22_S2.py.txt)

(a, b)

![octatetraene, ωB97X (2,2), S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_22_S2_30A.svg)**b** 30A · 0.0000\
−0.1573 · π

![octatetraene, ωB97X (2,2), S2 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_22_S2_28A.svg)**a** 28A · 2.0000\
−0.3753 · π

### ωB97X, (4,4)

S1, T1

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_wb_44_S1.py.txt)

(a, d)

![octatetraene, ωB97X (4,4), S1 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_44_S1_31A.svg)**d** 31A · 0.0000\
−0.0780 · π

![octatetraene, ωB97X (4,4), S1 T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_44_S1_28A.svg)**a** 28A · 2.0000\
−0.3682 · π

(b, c)

![octatetraene, ωB97X (4,4), S1 T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_44_S1_30A.svg)**c** 30A · 0.0004\
−0.1605 · π

![octatetraene, ωB97X (4,4), S1 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_44_S1_29A.svg)**b** 29A · 1.9996\
−0.2888 · π

**S2**, T2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_wb_44.py.txt)

(a, d)

![octatetraene, ωB97X (4,4), S2 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_44_31A.svg)**d** 31A · 0.0000\
−0.0967 · π

![octatetraene, ωB97X (4,4), S2 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_44_28A.svg)**a** 28A · 2.0000\
−0.3703 · π

(b, c)

![octatetraene, ωB97X (4,4), S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_44_30A.svg)**c** 30A · 0.0002\
−0.1807 · π

![octatetraene, ωB97X (4,4), S2 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_44_29A.svg)**b** 29A · 1.9998\
−0.2945 · π

### ωB97X, (6,6)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_wb_66.py.txt)

(a, f)

![octatetraene, ωB97X (6,6), S1 S2 T1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_66_32A.svg)**f** 32A · 0.0000\
−0.0530 · π

![octatetraene, ωB97X (6,6), S1 S2 T1 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_66_27A.svg)**a** 27A · 2.0000\
−0.4320 · π

(b, e)

![octatetraene, ωB97X (6,6), S1 S2 T1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_66_31A.svg)**e** 31A · 0.0000\
−0.0927 · π

![octatetraene, ωB97X (6,6), S1 S2 T1 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_66_28A.svg)**b** 28A · 2.0000\
−0.3689 · π

(c, d)

![octatetraene, ωB97X (6,6), S1 S2 T1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_66_30A.svg)**d** 30A · 0.0004\
−0.1624 · π

![octatetraene, ωB97X (6,6), S1 S2 T1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_66_29A.svg)**c** 29A · 1.9996\
−0.2937 · π

### ωB97X, (8,8)

**S1**

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_wb_88.py.txt)

(a, h)

![octatetraene, ωB97X (8,8), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_88_32A.svg)**h** 32A · 0.0000\
−0.0855 · π

![octatetraene, ωB97X (8,8), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_88_26A.svg)**a** 26A · 2.0000\
−0.4561 · π

(b, g)

![octatetraene, ωB97X (8,8), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_88_33A.svg)**g** 33A · 0.0000\
−0.0681 · π

![octatetraene, ωB97X (8,8), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_88_27A.svg)**b** 27A · 2.0000\
−0.4325 · π

(c, f)

![octatetraene, ωB97X (8,8), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_88_31A.svg)**f** 31A · 0.0000\
−0.1018 · π

![octatetraene, ωB97X (8,8), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_88_28A.svg)**c** 28A · 2.0000\
−0.3880 · π

(d, e)

![octatetraene, ωB97X (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_88_30A.svg)**e** 30A · 0.0008\
−0.1685 · π

![octatetraene, ωB97X (8,8), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_88_29A.svg)**d** 29A · 1.9992\
−0.2974 · π

S2

SA: PPS1, OSS7 (c→e), OSS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_wb_88_S2.py.txt)

(a, h)

![octatetraene, ωB97X (8,8), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_88_S2_32A.svg)**h** 32A · 0.0000\
−0.1552 · π

![octatetraene, ωB97X (8,8), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_88_S2_24A.svg)**a** 24A · 2.0000\
−0.4724 · π

(b, g)

![octatetraene, ωB97X (8,8), S2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_88_S2_31A.svg)**g** 31A · 0.0000\
−0.1666 · π

![octatetraene, ωB97X (8,8), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_88_S2_27A.svg)**b** 27A · 2.0000\
−0.4351 · π

(c, f)

![octatetraene, ωB97X (8,8), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_88_S2_33A.svg)**f** 33A · 0.0000\
−0.1255 · π

![octatetraene, ωB97X (8,8), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_88_S2_28A.svg)**c** 28A · 2.0000\
−0.3784 · π

(d, e)

![octatetraene, ωB97X (8,8), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_88_S2_30A.svg)**e** 30A · 0.0018\
−0.2121 · π

![octatetraene, ωB97X (8,8), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_88_S2_29A.svg)**d** 29A · 1.9982\
−0.3006 · π

**T1**, **T2**

SA: PPS1, OSS7 (c→e); triplet configurations T_PPS4 (d→e), T_PPS7 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_wb_88_T1.py.txt)

(a, h)

![octatetraene, ωB97X (8,8), T1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_88_T1_32A.svg)**h** 32A · 0.0000\
−0.1703 · π

![octatetraene, ωB97X (8,8), T1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_88_T1_24A.svg)**a** 24A · 2.0000\
−0.4661 · π

(b, g)

![octatetraene, ωB97X (8,8), T1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_88_T1_33A.svg)**g** 33A · 0.0000\
−0.1642 · π

![octatetraene, ωB97X (8,8), T1 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_88_T1_27A.svg)**b** 27A · 2.0000\
−0.4298 · π

(c, f)

![octatetraene, ωB97X (8,8), T1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_88_T1_31A.svg)**f** 31A · 0.0000\
−0.1909 · π

![octatetraene, ωB97X (8,8), T1 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_88_T1_28A.svg)**c** 28A · 2.0000\
−0.3842 · π

(d, e)

![octatetraene, ωB97X (8,8), T1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_88_T1_30A.svg)**e** 30A · 0.0047\
−0.1992 · π

![octatetraene, ωB97X (8,8), T1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_octatetraene/wb_88_T1_29A.svg)**d** 29A · 1.9953\
−0.3011 · π

[← nitroxyl](https://reksstudio.github.io/main/results/quest/quest5-nitroxyl/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest5-octatetraene) · [streptocyanine-C3 →](https://reksstudio.github.io/main/results/quest/quest5-strepto-c3/index.md)

## Linked files

[inputs/quest/quest5_octatetraene_bh_22.py](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_bh_22.py.txt)

[inputs/quest/quest5_octatetraene_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_bh_22_S2.py.txt)

[inputs/quest/quest5_octatetraene_bh_44.py](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_bh_44.py.txt)

[inputs/quest/quest5_octatetraene_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_bh_44_S2.py.txt)

[inputs/quest/quest5_octatetraene_bh_66.py](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_bh_66.py.txt)

[inputs/quest/quest5_octatetraene_bh_88.py](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_bh_88.py.txt)

[inputs/quest/quest5_octatetraene_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_bh_88_S2.py.txt)

[inputs/quest/quest5_octatetraene_bh_88_T1.py](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_bh_88_T1.py.txt)

[inputs/quest/quest5_octatetraene_bh_88_T2.py](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_bh_88_T2.py.txt)

[inputs/quest/quest5_octatetraene_m08_22.py](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_m08_22.py.txt)

[inputs/quest/quest5_octatetraene_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_m08_22_S2.py.txt)

[inputs/quest/quest5_octatetraene_m08_44.py](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_m08_44.py.txt)

[inputs/quest/quest5_octatetraene_m08_44_T1.py](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_m08_44_T1.py.txt)

[inputs/quest/quest5_octatetraene_m08_66.py](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_m08_66.py.txt)

[inputs/quest/quest5_octatetraene_m08_88.py](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_m08_88.py.txt)

[inputs/quest/quest5_octatetraene_m08_88_T1.py](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_m08_88_T1.py.txt)

[inputs/quest/quest5_octatetraene_wb_22.py](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_wb_22.py.txt)

[inputs/quest/quest5_octatetraene_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_wb_22_S2.py.txt)

[inputs/quest/quest5_octatetraene_wb_44_S1.py](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_wb_44_S1.py.txt)

[inputs/quest/quest5_octatetraene_wb_44.py](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_wb_44.py.txt)

[inputs/quest/quest5_octatetraene_wb_66.py](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_wb_66.py.txt)

[inputs/quest/quest5_octatetraene_wb_88.py](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_wb_88.py.txt)

[inputs/quest/quest5_octatetraene_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_wb_88_S2.py.txt)

[inputs/quest/quest5_octatetraene_wb_88_T1.py](https://reksstudio.github.io/inputs/quest/quest5_octatetraene_wb_88_T1.py.txt)
