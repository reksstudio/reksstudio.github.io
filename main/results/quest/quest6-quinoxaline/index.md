# quinoxaline (QUEST6) — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest6-quinoxaline/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# quinoxaline

QUEST6: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2: order in the TBE list of QUEST6, which holds intramolecular charge-transfer states only; S1 is in general not the lowest singlet.

[quinoxaline in QUEST7](https://reksstudio.github.io/main/results/quest/quest7-quinoxaline/index.md): S1, S2, T1 and T2.

[S1](#s1) · [S2](#s2) · [Orbitals](#orbitals)

![quinoxaline: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_quinoxaline.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>2</sub> 4.64 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 4.717 | +0.077 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 4.735 | +0.095 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.819 | +0.179 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88) | **4.659** | **+0.019** | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **4.640** | **+0.000** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 4.604 | −0.036 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.593 | −0.047 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 4.674 | +0.034 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 4.808 | +0.168 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 4.806 | +0.166 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.843 | +0.203 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88) | **4.679** | **+0.039** | B<sub>2</sub> | π→π<sup>\*</sup> |

### S2 {#s2}

TBE: A<sub>1</sub> 5.66 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 4.854 | −0.806 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s2) | 6.326 | +0.666 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 6.139 | +0.479 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88-s2) | **5.832** | **+0.171** | A<sub>1</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 4.906 | −0.754 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s2) | 4.885 | −0.775 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 6.199 | +0.539 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88) | **5.770** | **+0.110** | A<sub>1</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 5.133 | −0.527 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 5.201 | −0.459 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 5.308 | −0.352 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88-s2) | **5.961** | **+0.301** | A<sub>1</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_22.py.txt)

(a, b)

![quinoxaline, BH\&HLYP (2,2), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_22_35A.svg)**b** 35A · 0.0000\
−0.1366 · π

![quinoxaline, BH\&HLYP (2,2), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_22_34A.svg)**a** 34A · 2.0000\
−0.2991 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_22_S2.py.txt)

(a, b)

![quinoxaline, BH\&HLYP (2,2), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_22_S2_35A.svg)**b** 35A · 0.0000\
−0.1404 · π

![quinoxaline, BH\&HLYP (2,2), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_22_S2_33A.svg)**a** 33A · 2.0000\
−0.3124 · π

### BH\&HLYP, (4,4)

S1

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_44.py.txt)

(a, d)

![quinoxaline, BH\&HLYP (4,4), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_44_36A.svg)**d** 36A · 0.0000\
−0.0889 · π

![quinoxaline, BH\&HLYP (4,4), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_44_33A.svg)**a** 33A · 2.0000\
−0.3070 · π

(b, c)

![quinoxaline, BH\&HLYP (4,4), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_44_35A.svg)**c** 35A · 0.0000\
−0.1319 · π

![quinoxaline, BH\&HLYP (4,4), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_44_34A.svg)**b** 34A · 2.0000\
−0.2994 · π

S2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_44_S2.py.txt)

(a, d)

![quinoxaline, BH\&HLYP (4,4), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_44_S2_36A.svg)**d** 36A · 0.0000\
−0.1064 · π

![quinoxaline, BH\&HLYP (4,4), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_44_S2_34A.svg)**a** 34A · 2.0000\
−0.3059 · π

(b, c)

![quinoxaline, BH\&HLYP (4,4), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_44_S2_35A.svg)**c** 35A · 0.0000\
−0.1402 · π

![quinoxaline, BH\&HLYP (4,4), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_44_S2_33A.svg)**b** 33A · 2.0000\
−0.3084 · π

### BH\&HLYP, (6,6)

S1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_66.py.txt)

(a, f)

![quinoxaline, BH\&HLYP (6,6), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_66_37A.svg)**f** 37A · 0.0000\
−0.0827 · π

![quinoxaline, BH\&HLYP (6,6), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_66_31A.svg)**a** 31A · 2.0000\
−0.3944 · π

(b, e)

![quinoxaline, BH\&HLYP (6,6), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_66_36A.svg)**e** 36A · 0.0000\
−0.0949 · π

![quinoxaline, BH\&HLYP (6,6), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_66_33A.svg)**b** 33A · 2.0000\
−0.3103 · π

(c, d)

![quinoxaline, BH\&HLYP (6,6), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_66_35A.svg)**d** 35A · 0.0001\
−0.1413 · π

![quinoxaline, BH\&HLYP (6,6), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_66_34A.svg)**c** 34A · 1.9999\
−0.3043 · π

S2

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_66_S2.py.txt)

(a, f)

![quinoxaline, BH\&HLYP (6,6), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_66_S2_35A.svg)**f** 35A · 0.0000\
−0.1551 · π

![quinoxaline, BH\&HLYP (6,6), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_66_S2_32A.svg)**a** 32A · 2.0000\
−0.3195 · σ

(b, e)

![quinoxaline, BH\&HLYP (6,6), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_66_S2_36A.svg)**e** 36A · 0.0000\
−0.0916 · π

![quinoxaline, BH\&HLYP (6,6), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_66_S2_33A.svg)**b** 33A · 2.0000\
−0.3092 · π

(c, d)

![quinoxaline, BH\&HLYP (6,6), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_66_S2_37A.svg)**d** 37A · 0.0000\
−0.0858 · π

![quinoxaline, BH\&HLYP (6,6), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_66_S2_34A.svg)**c** 34A · 2.0000\
−0.2995 · π

### BH\&HLYP, (8,8)

**S1**

SA: PPS1, OSS4 (d→e); triplet configuration T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_88.py.txt)

(a, h)

![quinoxaline, BH\&HLYP (8,8), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_38A.svg)**h** 38A · 0.0000\
−0.0926 · π

![quinoxaline, BH\&HLYP (8,8), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_29A.svg)**a** 29A · 2.0000\
−0.4246 · π

(b, g)

![quinoxaline, BH\&HLYP (8,8), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_37A.svg)**g** 37A · 0.0000\
−0.1647 · π

![quinoxaline, BH\&HLYP (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_30A.svg)**b** 30A · 2.0000\
−0.4028 · π

(c, f)

![quinoxaline, BH\&HLYP (8,8), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_35A.svg)**f** 35A · 0.0000\
−0.1882 · π

![quinoxaline, BH\&HLYP (8,8), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_32A.svg)**c** 32A · 2.0000\
−0.3263 · π

(d, e)

![quinoxaline, BH\&HLYP (8,8), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_36A.svg)**e** 36A · 0.0000\
−0.1736 · π

![quinoxaline, BH\&HLYP (8,8), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/bh_88_33A.svg)**d** 33A · 2.0000\
−0.3178 · π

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

### M08-SO, (2,2)

**S1**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_22.py.txt)

(a, b)

![quinoxaline, M08-SO (2,2), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_22_35A.svg)**b** 35A · 0.0000\
−0.1546 · π

![quinoxaline, M08-SO (2,2), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_22_34A.svg)**a** 34A · 2.0000\
−0.3145 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_22_S2.py.txt)

(a, b)

![quinoxaline, M08-SO (2,2), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_22_S2_35A.svg)**b** 35A · 0.0000\
−0.1546 · π

![quinoxaline, M08-SO (2,2), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_22_S2_32A.svg)**a** 32A · 2.0000\
−0.3279 · π

### M08-SO, (4,4)

S1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_44.py.txt)

(a, d)

![quinoxaline, M08-SO (4,4), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_44_36A.svg)**d** 36A · 0.0000\
−0.1328 · π

![quinoxaline, M08-SO (4,4), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_44_33A.svg)**a** 33A · 2.0000\
−0.3252 · π

(b, c)

![quinoxaline, M08-SO (4,4), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_44_35A.svg)**c** 35A · 0.0000\
−0.1490 · π

![quinoxaline, M08-SO (4,4), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_44_34A.svg)**b** 34A · 2.0000\
−0.3214 · π

S2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_44_S2.py.txt)

(a, d)

![quinoxaline, M08-SO (4,4), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_44_S2_36A.svg)**d** 36A · 0.0000\
−0.1087 · π

![quinoxaline, M08-SO (4,4), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_44_S2_33A.svg)**a** 33A · 2.0000\
−0.3237 · π

(b, c)

![quinoxaline, M08-SO (4,4), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_44_S2_35A.svg)**c** 35A · 0.0000\
−0.1491 · π

![quinoxaline, M08-SO (4,4), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_44_S2_34A.svg)**b** 34A · 2.0000\
−0.3153 · π

### M08-SO, (6,6)

S1, S2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_66.py.txt)

(a, f)

![quinoxaline, M08-SO (6,6), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_66_37A.svg)**f** 37A · 0.0000\
−0.1032 · π

![quinoxaline, M08-SO (6,6), S1 S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_66_30A.svg)**a** 30A · 2.0000\
−0.4096 · π

(b, e)

![quinoxaline, M08-SO (6,6), S1 S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_66_36A.svg)**e** 36A · 0.0000\
−0.1143 · π

![quinoxaline, M08-SO (6,6), S1 S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_66_33A.svg)**b** 33A · 2.0000\
−0.3269 · π

(c, d)

![quinoxaline, M08-SO (6,6), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_66_35A.svg)**d** 35A · 0.0000\
−0.1596 · π

![quinoxaline, M08-SO (6,6), S1 S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_66_34A.svg)**c** 34A · 2.0000\
−0.3211 · π

### M08-SO, (8,8)

S1, **S2**

SA: PPS1, OSS7 (c→e), OSS8 (d→f); triplet configurations T_PPS7 (c→e), T_PPS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_88.py.txt)

(a, h)

![quinoxaline, M08-SO (8,8), S1 S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_38A.svg)**h** 38A · 0.0000\
−0.0973 · π

![quinoxaline, M08-SO (8,8), S1 S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_29A.svg)**a** 29A · 2.0000\
−0.4359 · π

(b, g)

![quinoxaline, M08-SO (8,8), S1 S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_36A.svg)**g** 36A · 0.0000\
−0.1822 · π

![quinoxaline, M08-SO (8,8), S1 S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_30A.svg)**b** 30A · 2.0000\
−0.4167 · π

(c, f)

![quinoxaline, M08-SO (8,8), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_37A.svg)**f** 37A · 0.0000\
−0.1332 · π

![quinoxaline, M08-SO (8,8), S1 S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_32A.svg)**c** 32A · 2.0000\
−0.3299 · π

(d, e)

![quinoxaline, M08-SO (8,8), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_35A.svg)**e** 35A · 0.0000\
−0.1876 · π

![quinoxaline, M08-SO (8,8), S1 S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/m08_88_33A.svg)**d** 33A · 2.0000\
−0.3246 · π

### ωB97X, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_22.py.txt)

(a, b)

![quinoxaline, ωB97X (2,2), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_22_35A.svg)**b** 35A · 0.0000\
−0.1797 · π

![quinoxaline, ωB97X (2,2), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_22_34A.svg)**a** 34A · 2.0000\
−0.3483 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_22_S2.py.txt)

(a, b)

![quinoxaline, ωB97X (2,2), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_22_S2_35A.svg)**b** 35A · 0.0000\
−0.1802 · π

![quinoxaline, ωB97X (2,2), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_22_S2_32A.svg)**a** 32A · 2.0000\
−0.3627 · π

### ωB97X, (4,4)

S1, S2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_44.py.txt)

(a, d)

![quinoxaline, ωB97X (4,4), S1 S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_44_36A.svg)**d** 36A · 0.0000\
−0.1317 · π

![quinoxaline, ωB97X (4,4), S1 S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_44_32A.svg)**a** 32A · 2.0000\
−0.3565 · π

(b, c)

![quinoxaline, ωB97X (4,4), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_44_35A.svg)**c** 35A · 0.0000\
−0.1710 · π

![quinoxaline, ωB97X (4,4), S1 S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_44_34A.svg)**b** 34A · 2.0000\
−0.3489 · π

### ωB97X, (6,6)

S1, S2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_66.py.txt)

(a, f)

![quinoxaline, ωB97X (6,6), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_66_37A.svg)**f** 37A · 0.0000\
−0.1263 · π

![quinoxaline, ωB97X (6,6), S1 S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_66_30A.svg)**a** 30A · 2.0000\
−0.4451 · π

(b, e)

![quinoxaline, ωB97X (6,6), S1 S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_66_36A.svg)**e** 36A · 0.0000\
−0.1363 · π

![quinoxaline, ωB97X (6,6), S1 S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_66_33A.svg)**b** 33A · 2.0000\
−0.3598 · π

(c, d)

![quinoxaline, ωB97X (6,6), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_66_35A.svg)**d** 35A · 0.0000\
−0.1851 · π

![quinoxaline, ωB97X (6,6), S1 S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_66_34A.svg)**c** 34A · 2.0000\
−0.3516 · π

### ωB97X, (8,8)

**S1**

SA: PPS1, OSS4 (d→e); triplet configuration T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_88.py.txt)

(a, h)

![quinoxaline, ωB97X (8,8), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_38A.svg)**h** 38A · 0.0000\
−0.1330 · π

![quinoxaline, ωB97X (8,8), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_28A.svg)**a** 28A · 2.0000\
−0.4787 · π

(b, g)

![quinoxaline, ωB97X (8,8), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_37A.svg)**g** 37A · 0.0000\
−0.2049 · π

![quinoxaline, ωB97X (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_30A.svg)**b** 30A · 2.0000\
−0.4507 · π

(c, f)

![quinoxaline, ωB97X (8,8), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_35A.svg)**f** 35A · 0.0000\
−0.2313 · π

![quinoxaline, ωB97X (8,8), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_32A.svg)**c** 32A · 2.0000\
−0.3748 · π

(d, e)

![quinoxaline, ωB97X (8,8), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_36A.svg)**e** 36A · 0.0000\
−0.2163 · π

![quinoxaline, ωB97X (8,8), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_33A.svg)**d** 33A · 2.0000\
−0.3656 · π

**S2**

SA: PPS1, OSS7 (c→e), OSS8 (d→f); triplet configurations T_PPS7 (c→e), T_PPS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_88_S2.py.txt)

(a, h)

![quinoxaline, ωB97X (8,8), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_S2_38A.svg)**h** 38A · 0.0000\
−0.1224 · π

![quinoxaline, ωB97X (8,8), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_S2_29A.svg)**a** 29A · 2.0000\
−0.4726 · π

(b, g)

![quinoxaline, ωB97X (8,8), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_S2_36A.svg)**g** 36A · 0.0000\
−0.2111 · π

![quinoxaline, ωB97X (8,8), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_S2_30A.svg)**b** 30A · 2.0000\
−0.4496 · π

(c, f)

![quinoxaline, ωB97X (8,8), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_S2_37A.svg)**f** 37A · 0.0000\
−0.1612 · π

![quinoxaline, ωB97X (8,8), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_S2_32A.svg)**c** 32A · 2.0000\
−0.3638 · π

(d, e)

![quinoxaline, ωB97X (8,8), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_S2_35A.svg)**e** 35A · 0.0000\
−0.2156 · π

![quinoxaline, ωB97X (8,8), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_quinoxaline/wb_88_S2_33A.svg)**d** 33A · 2.0000\
−0.3602 · π

[← phthalazine (QUEST6)](https://reksstudio.github.io/main/results/quest/quest6-phthalazine/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest6-quinoxaline) · [twisted DMABN →](https://reksstudio.github.io/main/results/quest/quest6-tdmabn/index.md)

## Linked files

[inputs/quest/quest6_quinoxaline_bh_22.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_22.py.txt)

[inputs/quest/quest6_quinoxaline_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_22_S2.py.txt)

[inputs/quest/quest6_quinoxaline_bh_44.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_44.py.txt)

[inputs/quest/quest6_quinoxaline_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_44_S2.py.txt)

[inputs/quest/quest6_quinoxaline_bh_66.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_66.py.txt)

[inputs/quest/quest6_quinoxaline_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_66_S2.py.txt)

[inputs/quest/quest6_quinoxaline_bh_88.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_88.py.txt)

[inputs/quest/quest6_quinoxaline_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_bh_88_S2.py.txt)

[inputs/quest/quest6_quinoxaline_m08_22.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_22.py.txt)

[inputs/quest/quest6_quinoxaline_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_22_S2.py.txt)

[inputs/quest/quest6_quinoxaline_m08_44.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_44.py.txt)

[inputs/quest/quest6_quinoxaline_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_44_S2.py.txt)

[inputs/quest/quest6_quinoxaline_m08_66.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_66.py.txt)

[inputs/quest/quest6_quinoxaline_m08_88.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_m08_88.py.txt)

[inputs/quest/quest6_quinoxaline_wb_22.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_22.py.txt)

[inputs/quest/quest6_quinoxaline_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_22_S2.py.txt)

[inputs/quest/quest6_quinoxaline_wb_44.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_44.py.txt)

[inputs/quest/quest6_quinoxaline_wb_66.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_66.py.txt)

[inputs/quest/quest6_quinoxaline_wb_88.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_88.py.txt)

[inputs/quest/quest6_quinoxaline_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest6_quinoxaline_wb_88_S2.py.txt)
