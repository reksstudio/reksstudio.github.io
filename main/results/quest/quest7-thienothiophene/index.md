# thienothiophene — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest7-thienothiophene/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# thienothiophene

QUEST7: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST7.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![thienothiophene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest7_thienothiophene.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* S

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>u</sub> 4.965 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 5.190 | +0.225 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 5.256 | +0.292 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s1) | 5.202 | +0.237 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88) | **5.166** | **+0.201** | B<sub>u</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 4.972 | +0.007 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s1) | 5.030 | +0.065 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **4.964** | **−0.001** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 4.889 | −0.076 | B<sub>u</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s1) | 5.340 | +0.375 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 5.390 | +0.425 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s1) | 5.331 | +0.366 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88) | **5.295** | **+0.330** | B<sub>u</sub> | π→π<sup>\*</sup> |

### S2 {#s2}

TBE: B<sub>u</sub> 5.243 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 5.190 | −0.053 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 5.585 | +0.342 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66-s2) | **5.502** | **+0.258** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 5.573 | +0.330 | B<sub>u</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 4.972 | −0.271 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 5.318 | +0.075 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66-s2) | **5.234** | **−0.010** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 5.352 | +0.109 | B<sub>u</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 5.341 | +0.098 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 5.713 | +0.470 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **5.586** | **+0.343** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 5.625 | +0.382 | B<sub>u</sub> | π→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>u</sub> 3.465 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 3.643 | +0.178 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 3.648 | +0.183 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **3.474** | **+0.010** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-t1) | 3.438 | −0.027 | B<sub>u</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 3.790 | +0.325 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s1) | 3.792 | +0.327 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **3.541** | **+0.076** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 3.687 | +0.222 | B<sub>u</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s1) | 3.814 | +0.349 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 3.822 | +0.357 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **3.598** | **+0.133** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 3.618 | +0.153 | B<sub>u</sub> | π→π<sup>\*</sup> |

### T2 {#t2}

TBE: B<sub>u</sub> 4.261 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22-t2) | **4.259** | **−0.002** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 4.366 | +0.105 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-t2) | 4.282 | +0.021 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-t1) | 4.320 | +0.059 | B<sub>u</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 3.790 | −0.471 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **4.290** | **+0.029** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-t2) | 4.347 | +0.086 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 4.376 | +0.115 | B<sub>u</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 3.814 | −0.447 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 4.456 | +0.195 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **4.376** | **+0.115** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 4.406 | +0.145 | B<sub>u</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>; S coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_bh_22_S1.py.txt)

(a, b)

![thienothiophene, BH\&HLYP (2,2), S1 T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_22_S1_37A.svg)**b** 37A · 0.0001\
−0.0994 · π

![thienothiophene, BH\&HLYP (2,2), S1 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_22_S1_36A.svg)**a** 36A · 1.9999\
−0.2656 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_bh_22.py.txt)

(a, b)

![thienothiophene, BH\&HLYP (2,2), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_22_37A.svg)**b** 37A · 0.0001\
−0.0994 · π

![thienothiophene, BH\&HLYP (2,2), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_22_36A.svg)**a** 36A · 1.9999\
−0.2656 · π

**T2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_bh_22_T2.py.txt)

(a, b)

![thienothiophene, BH\&HLYP (2,2), T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_22_T2_37A.svg)**b** 37A · 0.0000\
−0.0946 · π

![thienothiophene, BH\&HLYP (2,2), T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_22_T2_35A.svg)**a** 35A · 2.0000\
−0.2841 · π

### BH\&HLYP, (4,4)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_bh_44.py.txt)

(a, d)

![thienothiophene, BH\&HLYP (4,4), S1 S2 T1 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_44_38A.svg)**d** 38A · 0.0000\
−0.0593 · π

![thienothiophene, BH\&HLYP (4,4), S1 S2 T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_44_35A.svg)**a** 35A · 2.0000\
−0.2868 · π

(b, c)

![thienothiophene, BH\&HLYP (4,4), S1 S2 T1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_44_37A.svg)**c** 37A · 0.0000\
−0.1014 · π

![thienothiophene, BH\&HLYP (4,4), S1 S2 T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_44_36A.svg)**b** 36A · 2.0000\
−0.2733 · π

### BH\&HLYP, (6,6)

S1

SA: PPS1, OSS3 (c→d), OSS5 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_bh_66_S1.py.txt)

(a, f)

![thienothiophene, BH\&HLYP (6,6), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_66_S1_37A.svg)**f** 37A · 0.0000\
−0.1319 · π

![thienothiophene, BH\&HLYP (6,6), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_66_S1_34A.svg)**a** 34A · 2.0000\
−0.3518 · π

(b, e)

![thienothiophene, BH\&HLYP (6,6), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_66_S1_39A.svg)**e** 39A · 0.0000\
−0.0880 · π

![thienothiophene, BH\&HLYP (6,6), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_66_S1_35A.svg)**b** 35A · 2.0000\
−0.2873 · π

(c, d)

![thienothiophene, BH\&HLYP (6,6), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_66_S1_38A.svg)**d** 38A · 0.0000\
−0.1078 · π

![thienothiophene, BH\&HLYP (6,6), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_66_S1_36A.svg)**c** 36A · 2.0000\
−0.2736 · π

**S2**

SA: PPS1, OSS5 (b→d); triplet configurations T_PPS3 (c→d), T_PPS5 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_bh_66_S2.py.txt)

(a, f)

![thienothiophene, BH\&HLYP (6,6), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_66_S2_37A.svg)**f** 37A · 0.0000\
−0.1321 · π

![thienothiophene, BH\&HLYP (6,6), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_66_S2_34A.svg)**a** 34A · 2.0000\
−0.3492 · π

(b, e)

![thienothiophene, BH\&HLYP (6,6), S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_66_S2_39A.svg)**e** 39A · 0.0000\
−0.0873 · π

![thienothiophene, BH\&HLYP (6,6), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_66_S2_35A.svg)**b** 35A · 2.0000\
−0.2925 · π

(c, d)

![thienothiophene, BH\&HLYP (6,6), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_66_S2_38A.svg)**d** 38A · 0.0002\
−0.1256 · π

![thienothiophene, BH\&HLYP (6,6), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_66_S2_36A.svg)**c** 36A · 1.9998\
−0.2749 · π

**T1**

SA: PPS1, OSS3 (c→d), OSS5 (b→d), OSS6 (c→e); triplet configurations T_PPS3 (c→d), T_PPS5 (b→d), T_PPS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_bh_66.py.txt)

(a, f)

![thienothiophene, BH\&HLYP (6,6), T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_66_37A.svg)**f** 37A · 0.0000\
−0.1406 · π

![thienothiophene, BH\&HLYP (6,6), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_66_34A.svg)**a** 34A · 2.0000\
−0.3469 · π

(b, e)

![thienothiophene, BH\&HLYP (6,6), T1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_66_39A.svg)**e** 39A · 0.0000\
−0.0397 · π

![thienothiophene, BH\&HLYP (6,6), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_66_35A.svg)**b** 35A · 2.0000\
−0.2880 · π

(c, d)

![thienothiophene, BH\&HLYP (6,6), T1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_66_38A.svg)**d** 38A · 0.0000\
−0.1128 · π

![thienothiophene, BH\&HLYP (6,6), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_66_36A.svg)**c** 36A · 2.0000\
−0.2738 · π

T2

SA: PPS1, OSS3 (c→d), OSS5 (b→d); triplet configurations T_PPS3 (c→d), T_PPS5 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_bh_66_T2.py.txt)

(a, f)

![thienothiophene, BH\&HLYP (6,6), T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_66_T2_37A.svg)**f** 37A · 0.0000\
−0.1305 · π

![thienothiophene, BH\&HLYP (6,6), T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_66_T2_34A.svg)**a** 34A · 2.0000\
−0.3479 · π

(b, e)

![thienothiophene, BH\&HLYP (6,6), T2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_66_T2_39A.svg)**e** 39A · 0.0000\
−0.0863 · π

![thienothiophene, BH\&HLYP (6,6), T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_66_T2_35A.svg)**b** 35A · 2.0000\
−0.2871 · π

(c, d)

![thienothiophene, BH\&HLYP (6,6), T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_66_T2_38A.svg)**d** 38A · 0.0000\
−0.1132 · π

![thienothiophene, BH\&HLYP (6,6), T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_66_T2_36A.svg)**c** 36A · 2.0000\
−0.2743 · π

### BH\&HLYP, (8,8)

**S1**, S2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_bh_88.py.txt)

(a, h)

![thienothiophene, BH\&HLYP (8,8), S1 S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_88_38A.svg)**h** 38A · 0.0000\
−0.0810 · σ

![thienothiophene, BH\&HLYP (8,8), S1 S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_88_33A.svg)**a** 33A · 2.0000\
−0.4079 · σ

(b, g)

![thienothiophene, BH\&HLYP (8,8), S1 S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_88_39A.svg)**g** 39A · 0.0000\
−0.0758 · π

![thienothiophene, BH\&HLYP (8,8), S1 S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_88_34A.svg)**b** 34A · 2.0000\
−0.3456 · π

(c, f)

![thienothiophene, BH\&HLYP (8,8), S1 S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_88_40A.svg)**f** 40A · 0.0000\
−0.0397 · π

![thienothiophene, BH\&HLYP (8,8), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_88_35A.svg)**c** 35A · 2.0000\
−0.2893 · π

(d, e)

![thienothiophene, BH\&HLYP (8,8), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_88_37A.svg)**e** 37A · 0.0000\
−0.1070 · π

![thienothiophene, BH\&HLYP (8,8), S1 S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_88_36A.svg)**d** 36A · 2.0000\
−0.2744 · π

T1, T2

SA: PPS1, OSS4 (d→e), OSS7 (c→e); triplet configurations T_PPS4 (d→e), T_PPS7 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_bh_88_T1.py.txt)

(a, h)

![thienothiophene, BH\&HLYP (8,8), T1 T2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_88_T1_40A.svg)**h** 40A · 0.0000\
−0.1077 · σ

![thienothiophene, BH\&HLYP (8,8), T1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_88_T1_32A.svg)**a** 32A · 2.0000\
−0.4043 · σ

(b, g)

![thienothiophene, BH\&HLYP (8,8), T1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_88_T1_37A.svg)**g** 37A · 0.0000\
−0.1460 · π

![thienothiophene, BH\&HLYP (8,8), T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_88_T1_34A.svg)**b** 34A · 2.0000\
−0.3495 · π

(c, f)

![thienothiophene, BH\&HLYP (8,8), T1 T2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_88_T1_39A.svg)**f** 39A · 0.0000\
−0.1078 · π

![thienothiophene, BH\&HLYP (8,8), T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_88_T1_35A.svg)**c** 35A · 2.0000\
−0.2878 · π

(d, e)

![thienothiophene, BH\&HLYP (8,8), T1 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_88_T1_38A.svg)**e** 38A · 0.0000\
−0.1160 · π

![thienothiophene, BH\&HLYP (8,8), T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/bh_88_T1_36A.svg)**d** 36A · 2.0000\
−0.2758 · π

### M08-SO, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_m08_22.py.txt)

(a, b)

![thienothiophene, M08-SO (2,2), S1 T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_22_37A.svg)**b** 37A · 0.0000\
−0.1160 · π

![thienothiophene, M08-SO (2,2), S1 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_22_36A.svg)**a** 36A · 2.0000\
−0.2800 · π

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_m08_22_S2.py.txt)

(a, b)

![thienothiophene, M08-SO (2,2), S2 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_22_S2_37A.svg)**b** 37A · 0.0000\
−0.1159 · π

![thienothiophene, M08-SO (2,2), S2 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_22_S2_36A.svg)**a** 36A · 2.0000\
−0.2800 · π

### M08-SO, (4,4)

S1, T1

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_m08_44_S1.py.txt)

(a, d)

![thienothiophene, M08-SO (4,4), S1 T1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_44_S1_38A.svg)**d** 38A · 0.0000\
−0.0760 · π

![thienothiophene, M08-SO (4,4), S1 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_44_S1_35A.svg)**a** 35A · 2.0000\
−0.3002 · π

(b, c)

![thienothiophene, M08-SO (4,4), S1 T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_44_S1_37A.svg)**c** 37A · 0.0000\
−0.1177 · π

![thienothiophene, M08-SO (4,4), S1 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_44_S1_36A.svg)**b** 36A · 2.0000\
−0.2860 · π

S2, **T2**

SA: PPS1, OSS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_m08_44.py.txt)

(a, d)

![thienothiophene, M08-SO (4,4), S2 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_44_38A.svg)**d** 38A · 0.0000\
−0.1107 · π

![thienothiophene, M08-SO (4,4), S2 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_44_35A.svg)**a** 35A · 2.0000\
−0.2985 · π

(b, c)

![thienothiophene, M08-SO (4,4), S2 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_44_37A.svg)**c** 37A · 0.0000\
−0.1322 · π

![thienothiophene, M08-SO (4,4), S2 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_44_36A.svg)**b** 36A · 2.0000\
−0.2862 · π

### M08-SO, (6,6)

**S1**, **T1**

SA: PPS1, OSS3 (c→d), OSS5 (b→d); triplet configurations T_PPS3 (c→d), T_PPS5 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_m08_66.py.txt)

(a, f)

![thienothiophene, M08-SO (6,6), S1 T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_66_37A.svg)**f** 37A · 0.0000\
−0.1406 · π

![thienothiophene, M08-SO (6,6), S1 T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_66_34A.svg)**a** 34A · 2.0000\
−0.3602 · π

(b, e)

![thienothiophene, M08-SO (6,6), S1 T1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_66_39A.svg)**e** 39A · 0.0000\
−0.0986 · π

![thienothiophene, M08-SO (6,6), S1 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_66_35A.svg)**b** 35A · 2.0000\
−0.3001 · π

(c, d)

![thienothiophene, M08-SO (6,6), S1 T1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_66_38A.svg)**d** 38A · 0.0000\
−0.1275 · π

![thienothiophene, M08-SO (6,6), S1 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_66_36A.svg)**c** 36A · 2.0000\
−0.2867 · π

**S2**

SA: PPS1, OSS5 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_m08_66_S2.py.txt)

(a, f)

![thienothiophene, M08-SO (6,6), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_66_S2_37A.svg)**f** 37A · 0.0000\
−0.1441 · π

![thienothiophene, M08-SO (6,6), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_66_S2_34A.svg)**a** 34A · 2.0000\
−0.3665 · π

(b, e)

![thienothiophene, M08-SO (6,6), S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_66_S2_39A.svg)**e** 39A · 0.0000\
−0.1000 · π

![thienothiophene, M08-SO (6,6), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_66_S2_35A.svg)**b** 35A · 2.0000\
−0.3032 · π

(c, d)

![thienothiophene, M08-SO (6,6), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_66_S2_38A.svg)**d** 38A · 0.0000\
−0.1405 · π

![thienothiophene, M08-SO (6,6), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_66_S2_36A.svg)**c** 36A · 2.0000\
−0.2908 · π

T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d); triplet configuration T_PPS5 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_m08_66_T2.py.txt)

(a, f)

![thienothiophene, M08-SO (6,6), T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_66_T2_38A.svg)**f** 38A · 0.0000\
−0.0866 · π

![thienothiophene, M08-SO (6,6), T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_66_T2_34A.svg)**a** 34A · 2.0000\
−0.3563 · π

(b, e)

![thienothiophene, M08-SO (6,6), T2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_66_T2_39A.svg)**e** 39A · 0.0000\
−0.0511 · π

![thienothiophene, M08-SO (6,6), T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_66_T2_35A.svg)**b** 35A · 2.0000\
−0.3017 · π

(c, d)

![thienothiophene, M08-SO (6,6), T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_66_T2_37A.svg)**d** 37A · 0.0000\
−0.1227 · π

![thienothiophene, M08-SO (6,6), T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_66_T2_36A.svg)**c** 36A · 2.0000\
−0.2861 · π

### M08-SO, (8,8)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_m08_88.py.txt)

(a, h)

![thienothiophene, M08-SO (8,8), S1 S2 T1 T2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_88_39A.svg)**h** 39A · 0.0000\
−0.0913 · σ

![thienothiophene, M08-SO (8,8), S1 S2 T1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_88_33A.svg)**a** 33A · 2.0000\
−0.4148 · σ

(b, g)

![thienothiophene, M08-SO (8,8), S1 S2 T1 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_88_38A.svg)**g** 38A · 0.0000\
−0.0931 · π

![thienothiophene, M08-SO (8,8), S1 S2 T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_88_34A.svg)**b** 34A · 2.0000\
−0.3583 · π

(c, f)

![thienothiophene, M08-SO (8,8), S1 S2 T1 T2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_88_40A.svg)**f** 40A · 0.0000\
−0.0575 · π

![thienothiophene, M08-SO (8,8), S1 S2 T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_88_35A.svg)**c** 35A · 2.0000\
−0.3027 · π

(d, e)

![thienothiophene, M08-SO (8,8), S1 S2 T1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_88_37A.svg)**e** 37A · 0.0000\
−0.1234 · π

![thienothiophene, M08-SO (8,8), S1 S2 T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/m08_88_36A.svg)**d** 36A · 2.0000\
−0.2880 · π

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_wb_22_S1.py.txt)

(a, b)

![thienothiophene, ωB97X (2,2), S1 T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_22_S1_37A.svg)**b** 37A · 0.0001\
−0.1428 · π

![thienothiophene, ωB97X (2,2), S1 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_22_S1_36A.svg)**a** 36A · 1.9999\
−0.3165 · π

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_wb_22.py.txt)

(a, b)

![thienothiophene, ωB97X (2,2), S2 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_22_37A.svg)**b** 37A · 0.0001\
−0.1428 · π

![thienothiophene, ωB97X (2,2), S2 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_22_36A.svg)**a** 36A · 1.9999\
−0.3164 · π

### ωB97X, (4,4)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_wb_44.py.txt)

(a, d)

![thienothiophene, ωB97X (4,4), S1 S2 T1 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_44_38A.svg)**d** 38A · 0.0000\
−0.0955 · π

![thienothiophene, ωB97X (4,4), S1 S2 T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_44_35A.svg)**a** 35A · 2.0000\
−0.3348 · π

(b, c)

![thienothiophene, ωB97X (4,4), S1 S2 T1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_44_37A.svg)**c** 37A · 0.0000\
−0.1437 · π

![thienothiophene, ωB97X (4,4), S1 S2 T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_44_36A.svg)**b** 36A · 2.0000\
−0.3190 · π

### ωB97X, (6,6)

S1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d); triplet configuration T_PPS5 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_wb_66_S1.py.txt)

(a, f)

![thienothiophene, ωB97X (6,6), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_66_S1_38A.svg)**f** 38A · 0.0000\
−0.1046 · π

![thienothiophene, ωB97X (6,6), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_66_S1_34A.svg)**a** 34A · 2.0000\
−0.3914 · π

(b, e)

![thienothiophene, ωB97X (6,6), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_66_S1_39A.svg)**e** 39A · 0.0000\
−0.0689 · π

![thienothiophene, ωB97X (6,6), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_66_S1_35A.svg)**b** 35A · 2.0000\
−0.3356 · π

(c, d)

![thienothiophene, ωB97X (6,6), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_66_S1_37A.svg)**d** 37A · 0.0000\
−0.1496 · π

![thienothiophene, ωB97X (6,6), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_66_S1_36A.svg)**c** 36A · 2.0000\
−0.3180 · π

**S2**, **T1**, **T2**

SA: PPS1, OSS3 (c→d), OSS5 (b→d); triplet configurations T_PPS3 (c→d), T_PPS5 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_wb_66.py.txt)

(a, f)

![thienothiophene, ωB97X (6,6), S2 T1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_66_37A.svg)**f** 37A · 0.0000\
−0.1713 · π

![thienothiophene, ωB97X (6,6), S2 T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_66_34A.svg)**a** 34A · 2.0000\
−0.3972 · π

(b, e)

![thienothiophene, ωB97X (6,6), S2 T1 T2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_66_39A.svg)**e** 39A · 0.0000\
−0.1299 · π

![thienothiophene, ωB97X (6,6), S2 T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_66_35A.svg)**b** 35A · 2.0000\
−0.3368 · π

(c, d)

![thienothiophene, ωB97X (6,6), S2 T1 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_66_38A.svg)**d** 38A · 0.0000\
−0.1555 · π

![thienothiophene, ωB97X (6,6), S2 T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_66_36A.svg)**c** 36A · 2.0000\
−0.3219 · π

### ωB97X, (8,8)

**S1**

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_wb_88.py.txt)

(a, h)

![thienothiophene, ωB97X (8,8), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_88_39A.svg)**h** 39A · 0.0000\
−0.1058 · σ

![thienothiophene, ωB97X (8,8), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_88_33A.svg)**a** 33A · 2.0000\
−0.4484 · σ

(b, g)

![thienothiophene, ωB97X (8,8), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_88_38A.svg)**g** 38A · 0.0000\
−0.1105 · π

![thienothiophene, ωB97X (8,8), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_88_34A.svg)**b** 34A · 2.0000\
−0.3932 · π

(c, f)

![thienothiophene, ωB97X (8,8), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_88_40A.svg)**f** 40A · 0.0000\
−0.0757 · π

![thienothiophene, ωB97X (8,8), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_88_35A.svg)**c** 35A · 2.0000\
−0.3372 · π

(d, e)

![thienothiophene, ωB97X (8,8), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_88_37A.svg)**e** 37A · 0.0000\
−0.1490 · π

![thienothiophene, ωB97X (8,8), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_88_36A.svg)**d** 36A · 2.0000\
−0.3188 · π

S2, T1, T2

SA: PPS1, OSS4 (d→e), OSS7 (c→e); triplet configurations T_PPS4 (d→e), T_PPS7 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_wb_88_S2.py.txt)

(a, h)

![thienothiophene, ωB97X (8,8), S2 T1 T2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_88_S2_40A.svg)**h** 40A · 0.0000\
−0.1392 · σ

![thienothiophene, ωB97X (8,8), S2 T1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_88_S2_32A.svg)**a** 32A · 2.0000\
−0.4474 · σ

(b, g)

![thienothiophene, ωB97X (8,8), S2 T1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_88_S2_37A.svg)**g** 37A · 0.0000\
−0.1850 · π

![thienothiophene, ωB97X (8,8), S2 T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_88_S2_34A.svg)**b** 34A · 2.0000\
−0.3984 · π

(c, f)

![thienothiophene, ωB97X (8,8), S2 T1 T2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_88_S2_39A.svg)**f** 39A · 0.0000\
−0.1493 · π

![thienothiophene, ωB97X (8,8), S2 T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_88_S2_35A.svg)**c** 35A · 2.0000\
−0.3374 · π

(d, e)

![thienothiophene, ωB97X (8,8), S2 T1 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_88_S2_38A.svg)**e** 38A · 0.0000\
−0.1580 · π

![thienothiophene, ωB97X (8,8), S2 T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_thienothiophene/wb_88_S2_36A.svg)**d** 36A · 2.0000\
−0.3229 · π

[← quinoxaline (QUEST7)](https://reksstudio.github.io/main/results/quest/quest7-quinoxaline/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest7-thienothiophene) · [TTF →](https://reksstudio.github.io/main/results/quest/quest7-ttf/index.md)

## Linked files

[inputs/quest/quest7_thienothiophene_bh_22_S1.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_bh_22_S1.py.txt)

[inputs/quest/quest7_thienothiophene_bh_22.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_bh_22.py.txt)

[inputs/quest/quest7_thienothiophene_bh_22_T2.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_bh_22_T2.py.txt)

[inputs/quest/quest7_thienothiophene_bh_44.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_bh_44.py.txt)

[inputs/quest/quest7_thienothiophene_bh_66_S1.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_bh_66_S1.py.txt)

[inputs/quest/quest7_thienothiophene_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_bh_66_S2.py.txt)

[inputs/quest/quest7_thienothiophene_bh_66.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_bh_66.py.txt)

[inputs/quest/quest7_thienothiophene_bh_66_T2.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_bh_66_T2.py.txt)

[inputs/quest/quest7_thienothiophene_bh_88.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_bh_88.py.txt)

[inputs/quest/quest7_thienothiophene_bh_88_T1.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_bh_88_T1.py.txt)

[inputs/quest/quest7_thienothiophene_m08_22.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_m08_22.py.txt)

[inputs/quest/quest7_thienothiophene_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_m08_22_S2.py.txt)

[inputs/quest/quest7_thienothiophene_m08_44_S1.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_m08_44_S1.py.txt)

[inputs/quest/quest7_thienothiophene_m08_44.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_m08_44.py.txt)

[inputs/quest/quest7_thienothiophene_m08_66.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_m08_66.py.txt)

[inputs/quest/quest7_thienothiophene_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_m08_66_S2.py.txt)

[inputs/quest/quest7_thienothiophene_m08_66_T2.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_m08_66_T2.py.txt)

[inputs/quest/quest7_thienothiophene_m08_88.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_m08_88.py.txt)

[inputs/quest/quest7_thienothiophene_wb_22_S1.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_wb_22_S1.py.txt)

[inputs/quest/quest7_thienothiophene_wb_22.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_wb_22.py.txt)

[inputs/quest/quest7_thienothiophene_wb_44.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_wb_44.py.txt)

[inputs/quest/quest7_thienothiophene_wb_66_S1.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_wb_66_S1.py.txt)

[inputs/quest/quest7_thienothiophene_wb_66.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_wb_66.py.txt)

[inputs/quest/quest7_thienothiophene_wb_88.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_wb_88.py.txt)

[inputs/quest/quest7_thienothiophene_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest7_thienothiophene_wb_88_S2.py.txt)
