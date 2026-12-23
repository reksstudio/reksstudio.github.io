# thiophene — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-thiophene/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# thiophene

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![thiophene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_thiophene.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* S

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: A<sub>1</sub> 5.64 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 6.182 | +0.542 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **5.649** | **+0.009** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 6.012 | +0.372 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 6.102 | +0.462 | A<sub>1</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t2) | 6.051 | +0.411 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **5.736** | **+0.096** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 5.938 | +0.298 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 6.009 | +0.369 | A<sub>1</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t2) | 6.289 | +0.649 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **5.758** | **+0.118** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 6.046 | +0.406 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 6.097 | +0.457 | A<sub>1</sub> | π→π<sup>\*</sup> |

### S2 {#s2}

TBE: B<sub>2</sub> 5.98 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **6.042** | **+0.061** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s2) | 6.146 | +0.166 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 6.199 | +0.219 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 6.207 | +0.227 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 5.763 | −0.217 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **6.014** | **+0.034** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 5.820 | −0.160 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 5.810 | −0.170 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22) | **5.958** | **−0.022** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s2) | 6.056 | +0.075 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 6.101 | +0.121 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 6.072 | +0.092 | B<sub>2</sub> | π→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>2</sub> 3.97 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **3.957** | **−0.014** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 4.080 | +0.110 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.124 | +0.154 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.091 | +0.121 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **4.079** | **+0.109** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t1) | 4.219 | +0.249 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.320 | +0.350 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 4.281 | +0.311 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22-t1) | **3.996** | **+0.026** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-t1) | 4.221 | +0.251 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.266 | +0.296 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 4.197 | +0.227 | B<sub>2</sub> | π→π<sup>\*</sup> |

### T2 {#t2}

TBE: A<sub>1</sub> 4.76 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 4.672 | −0.088 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **4.764** | **+0.004** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.986 | +0.226 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 5.119 | +0.359 | A<sub>1</sub> | π→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22-t2) | **4.741** | **−0.019** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t2) | 4.840 | +0.080 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 5.099 | +0.339 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 5.228 | +0.468 | A<sub>1</sub> | π→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22-t2) | **4.760** | **+0.000** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-t2) | 4.810 | +0.050 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 5.084 | +0.324 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 5.168 | +0.408 | A<sub>1</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; S coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiophene_bh_22_S1.py.txt)

(a, b)

![thiophene, BH\&HLYP (2,2), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_22_S1_23A.svg)**b** 23A · 0.0000\
−0.0968 · π

![thiophene, BH\&HLYP (2,2), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_22_S1_21A.svg)**a** 21A · 2.0000\
−0.3133 · π

**S2**, **T1**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiophene_bh_22.py.txt)

(a, b)

![thiophene, BH\&HLYP (2,2), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_22_23A.svg)**b** 23A · 0.0002\
−0.1001 · π

![thiophene, BH\&HLYP (2,2), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_22_22A.svg)**a** 22A · 1.9998\
−0.2916 · π

### BH\&HLYP, (4,4)

**S1**, T1, **T2**

SA: PPS1, OSS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiophene_bh_44.py.txt)

(a, d)

![thiophene, BH\&HLYP (4,4), S1 T1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_44_24A.svg)**d** 24A · 0.0000\
−0.0979 · π

![thiophene, BH\&HLYP (4,4), S1 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_44_21A.svg)**a** 21A · 2.0000\
−0.3186 · π

(b, c)

![thiophene, BH\&HLYP (4,4), S1 T1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_44_23A.svg)**c** 23A · 0.0005\
−0.1206 · π

![thiophene, BH\&HLYP (4,4), S1 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_44_22A.svg)**b** 22A · 1.9995\
−0.2988 · π

S2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiophene_bh_44_S2.py.txt)

(a, d)

![thiophene, BH\&HLYP (4,4), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_44_S2_24A.svg)**d** 24A · 0.0000\
−0.0807 · σ

![thiophene, BH\&HLYP (4,4), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_44_S2_21A.svg)**a** 21A · 2.0000\
−0.3224 · π

(b, c)

![thiophene, BH\&HLYP (4,4), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_44_S2_23A.svg)**c** 23A · 0.0002\
−0.1176 · π

![thiophene, BH\&HLYP (4,4), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_44_S2_22A.svg)**b** 22A · 1.9998\
−0.2993 · π

### BH\&HLYP, (6,6)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiophene_bh_66.py.txt)

(a, f)

![thiophene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_66_25A.svg)**f** 25A · 0.0000\
−0.0405 · σ<sup>f</sup>

![thiophene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_66_17A.svg)**a** 17A · 2.0000\
−0.4973 · σ

(b, e)

![thiophene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_66_24A.svg)**e** 24A · 0.0000\
−0.0679 · π

![thiophene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_66_21A.svg)**b** 21A · 2.0000\
−0.3411 · π

(c, d)

![thiophene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_66_23A.svg)**d** 23A · 0.0003\
−0.1237 · π

![thiophene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_66_22A.svg)**c** 22A · 1.9997\
−0.3197 · π

### BH\&HLYP, (8,8)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiophene_bh_88.py.txt)

(a, h)

![thiophene, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_88_25A.svg)**h** 25A · 0.0000\
−0.0702 · σ<sup>f</sup>

![thiophene, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_88_16A.svg)**a** 16A · 2.0000\
−0.5298 · σ

(b, g)

![thiophene, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_88_26A.svg)**g** 26A · 0.0000\
−0.0518 · σ<sup>f</sup>

![thiophene, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_88_17A.svg)**b** 17A · 2.0000\
−0.5100 · σ

(c, f)

![thiophene, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_88_24A.svg)**f** 24A · 0.0000\
−0.0985 · π

![thiophene, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_88_21A.svg)**c** 21A · 2.0000\
−0.3442 · π

(d, e)

![thiophene, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_88_23A.svg)**e** 23A · 0.0003\
−0.1355 · π

![thiophene, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/bh_88_22A.svg)**d** 22A · 1.9997\
−0.3286 · π

### M08-SO, (2,2)

S1, **T2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiophene_m08_22_T2.py.txt)

(a, b)

![thiophene, M08-SO (2,2), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_22_T2_23A.svg)**b** 23A · 0.0000\
−0.1112 · π

![thiophene, M08-SO (2,2), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_22_T2_21A.svg)**a** 21A · 2.0000\
−0.3237 · π

S2, **T1**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiophene_m08_22.py.txt)

(a, b)

![thiophene, M08-SO (2,2), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_22_23A.svg)**b** 23A · 0.0001\
−0.1280 · π

![thiophene, M08-SO (2,2), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_22_22A.svg)**a** 22A · 1.9999\
−0.3136 · π

### M08-SO, (4,4)

**S1**, **S2**

SA: PPS1, OSS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiophene_m08_44.py.txt)

(a, d)

![thiophene, M08-SO (4,4), S1 S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_44_24A.svg)**d** 24A · 0.0000\
−0.1088 · π

![thiophene, M08-SO (4,4), S1 S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_44_21A.svg)**a** 21A · 2.0000\
−0.3286 · π

(b, c)

![thiophene, M08-SO (4,4), S1 S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_44_23A.svg)**c** 23A · 0.0001\
−0.1334 · π

![thiophene, M08-SO (4,4), S1 S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_44_22A.svg)**b** 22A · 1.9999\
−0.3123 · π

T1

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiophene_m08_44_T1.py.txt)

(a, d)

![thiophene, M08-SO (4,4), T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_44_T1_24A.svg)**d** 24A · 0.0000\
−0.1170 · π

![thiophene, M08-SO (4,4), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_44_T1_21A.svg)**a** 21A · 2.0000\
−0.3373 · π

(b, c)

![thiophene, M08-SO (4,4), T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_44_T1_23A.svg)**c** 23A · 0.0000\
−0.1348 · π

![thiophene, M08-SO (4,4), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_44_T1_22A.svg)**b** 22A · 2.0000\
−0.3124 · π

T2

SA: PPS1, OSS3 (a→c); triplet configuration T_PPS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiophene_m08_44_T2.py.txt)

(a, d)

![thiophene, M08-SO (4,4), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_44_T2_24A.svg)**d** 24A · 0.0000\
−0.1060 · π

![thiophene, M08-SO (4,4), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_44_T2_21A.svg)**a** 21A · 2.0000\
−0.3344 · π

(b, c)

![thiophene, M08-SO (4,4), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_44_T2_23A.svg)**c** 23A · 0.0000\
−0.1330 · π

![thiophene, M08-SO (4,4), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_44_T2_22A.svg)**b** 22A · 2.0000\
−0.3076 · π

### M08-SO, (6,6)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiophene_m08_66.py.txt)

(a, f)

![thiophene, M08-SO (6,6), S1 S2 T1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_66_25A.svg)**f** 25A · 0.0000\
−0.0483 · σ<sup>f</sup>

![thiophene, M08-SO (6,6), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_66_17A.svg)**a** 17A · 2.0000\
−0.4973 · σ

(b, e)

![thiophene, M08-SO (6,6), S1 S2 T1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_66_24A.svg)**e** 24A · 0.0000\
−0.0863 · π

![thiophene, M08-SO (6,6), S1 S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_66_21A.svg)**b** 21A · 2.0000\
−0.3519 · π

(c, d)

![thiophene, M08-SO (6,6), S1 S2 T1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_66_23A.svg)**d** 23A · 0.0000\
−0.1393 · π

![thiophene, M08-SO (6,6), S1 S2 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_66_22A.svg)**c** 22A · 2.0000\
−0.3331 · π

### M08-SO, (8,8)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiophene_m08_88.py.txt)

(a, h)

![thiophene, M08-SO (8,8), S1 S2 T1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_88_25A.svg)**h** 25A · 0.0000\
−0.0804 · σ<sup>f</sup>

![thiophene, M08-SO (8,8), S1 S2 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_88_16A.svg)**a** 16A · 2.0000\
−0.5277 · σ

(b, g)

![thiophene, M08-SO (8,8), S1 S2 T1 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_88_26A.svg)**g** 26A · 0.0000\
−0.0589 · σ<sup>f</sup>

![thiophene, M08-SO (8,8), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_88_17A.svg)**b** 17A · 2.0000\
−0.5095 · σ

(c, f)

![thiophene, M08-SO (8,8), S1 S2 T1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_88_24A.svg)**f** 24A · 0.0000\
−0.1144 · π

![thiophene, M08-SO (8,8), S1 S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_88_21A.svg)**c** 21A · 2.0000\
−0.3540 · π

(d, e)

![thiophene, M08-SO (8,8), S1 S2 T1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_88_23A.svg)**e** 23A · 0.0000\
−0.1492 · π

![thiophene, M08-SO (8,8), S1 S2 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/m08_88_22A.svg)**d** 22A · 2.0000\
−0.3403 · π

### ωB97X, (2,2)

S1, **T2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiophene_wb_22_T2.py.txt)

(a, b)

![thiophene, ωB97X (2,2), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_22_T2_23A.svg)**b** 23A · 0.0000\
−0.1411 · π

![thiophene, ωB97X (2,2), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_22_T2_21A.svg)**a** 21A · 2.0000\
−0.3613 · π

**S2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiophene_wb_22.py.txt)

(a, b)

![thiophene, ωB97X (2,2), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_22_23A.svg)**b** 23A · 0.0001\
−0.1505 · π

![thiophene, ωB97X (2,2), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_22_22A.svg)**a** 22A · 1.9999\
−0.3425 · π

**T1**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiophene_wb_22_T1.py.txt)

(a, b)

![thiophene, ωB97X (2,2), T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_22_T1_23A.svg)**b** 23A · 0.0002\
−0.1609 · π

![thiophene, ωB97X (2,2), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_22_T1_22A.svg)**a** 22A · 1.9998\
−0.3507 · π

### ωB97X, (4,4)

**S1**

SA: PPS1, OSS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiophene_wb_44.py.txt)

(a, d)

![thiophene, ωB97X (4,4), S1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_44_24A.svg)**d** 24A · 0.0000\
−0.1405 · π

![thiophene, ωB97X (4,4), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_44_21A.svg)**a** 21A · 2.0000\
−0.3661 · π

(b, c)

![thiophene, ωB97X (4,4), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_44_23A.svg)**c** 23A · 0.0002\
−0.1641 · π

![thiophene, ωB97X (4,4), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_44_22A.svg)**b** 22A · 1.9998\
−0.3480 · π

S2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiophene_wb_44_S2.py.txt)

(a, d)

![thiophene, ωB97X (4,4), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_44_S2_24A.svg)**d** 24A · 0.0000\
−0.1192 · σ

![thiophene, ωB97X (4,4), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_44_S2_21A.svg)**a** 21A · 2.0000\
−0.3696 · π

(b, c)

![thiophene, ωB97X (4,4), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_44_S2_23A.svg)**c** 23A · 0.0001\
−0.1657 · π

![thiophene, ωB97X (4,4), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_44_S2_22A.svg)**b** 22A · 1.9999\
−0.3488 · π

T1

SA: PPS1, OSS3 (a→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiophene_wb_44_T1.py.txt)

(a, d)

![thiophene, ωB97X (4,4), T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_44_T1_24A.svg)**d** 24A · 0.0000\
−0.0923 · π

![thiophene, ωB97X (4,4), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_44_T1_21A.svg)**a** 21A · 2.0000\
−0.3612 · π

(b, c)

![thiophene, ωB97X (4,4), T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_44_T1_23A.svg)**c** 23A · 0.0001\
−0.1612 · π

![thiophene, ωB97X (4,4), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_44_T1_22A.svg)**b** 22A · 1.9999\
−0.3449 · π

T2

SA: PPS1, OSS3 (a→c); triplet configuration T_PPS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiophene_wb_44_T2.py.txt)

(a, d)

![thiophene, ωB97X (4,4), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_44_T2_24A.svg)**d** 24A · 0.0000\
−0.1363 · π

![thiophene, ωB97X (4,4), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_44_T2_21A.svg)**a** 21A · 2.0000\
−0.3725 · π

(b, c)

![thiophene, ωB97X (4,4), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_44_T2_23A.svg)**c** 23A · 0.0001\
−0.1648 · π

![thiophene, ωB97X (4,4), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_44_T2_22A.svg)**b** 22A · 1.9999\
−0.3431 · π

### ωB97X, (6,6)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiophene_wb_66.py.txt)

(a, f)

![thiophene, ωB97X (6,6), S1 S2 T1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_66_25A.svg)**f** 25A · 0.0000\
−0.0519 · σ<sup>f</sup>

![thiophene, ωB97X (6,6), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_66_17A.svg)**a** 17A · 2.0000\
−0.5328 · σ

(b, e)

![thiophene, ωB97X (6,6), S1 S2 T1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_66_24A.svg)**e** 24A · 0.0000\
−0.1162 · π

![thiophene, ωB97X (6,6), S1 S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_66_21A.svg)**b** 21A · 2.0000\
−0.3917 · π

(c, d)

![thiophene, ωB97X (6,6), S1 S2 T1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_66_23A.svg)**d** 23A · 0.0001\
−0.1715 · π

![thiophene, ωB97X (6,6), S1 S2 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_66_22A.svg)**c** 22A · 1.9999\
−0.3710 · π

### ωB97X, (8,8)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiophene_wb_88.py.txt)

(a, h)

![thiophene, ωB97X (8,8), S1 S2 T1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_88_25A.svg)**h** 25A · 0.0000\
−0.0854 · σ<sup>f</sup>

![thiophene, ωB97X (8,8), S1 S2 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_88_16A.svg)**a** 16A · 2.0000\
−0.5649 · σ

(b, g)

![thiophene, ωB97X (8,8), S1 S2 T1 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_88_26A.svg)**g** 26A · 0.0000\
−0.0648 · σ<sup>f</sup>

![thiophene, ωB97X (8,8), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_88_17A.svg)**b** 17A · 2.0000\
−0.5432 · σ

(c, f)

![thiophene, ωB97X (8,8), S1 S2 T1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_88_24A.svg)**f** 24A · 0.0000\
−0.1446 · π

![thiophene, ωB97X (8,8), S1 S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_88_21A.svg)**c** 21A · 2.0000\
−0.3936 · π

(d, e)

![thiophene, ωB97X (8,8), S1 S2 T1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_88_23A.svg)**e** 23A · 0.0001\
−0.1828 · π

![thiophene, ωB97X (8,8), S1 S2 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thiophene/wb_88_22A.svg)**d** 22A · 1.9999\
−0.3790 · π

[← thioacetone](https://reksstudio.github.io/main/results/quest/quest3-thioacetone/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-thiophene) · [thiopropynal →](https://reksstudio.github.io/main/results/quest/quest3-thiopropynal/index.md)

## Linked files

[inputs/quest/quest3_thiophene_bh_22_S1.py](https://reksstudio.github.io/inputs/quest/quest3_thiophene_bh_22_S1.py.txt)

[inputs/quest/quest3_thiophene_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_thiophene_bh_22.py.txt)

[inputs/quest/quest3_thiophene_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_thiophene_bh_44.py.txt)

[inputs/quest/quest3_thiophene_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_thiophene_bh_44_S2.py.txt)

[inputs/quest/quest3_thiophene_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_thiophene_bh_66.py.txt)

[inputs/quest/quest3_thiophene_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_thiophene_bh_88.py.txt)

[inputs/quest/quest3_thiophene_m08_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_thiophene_m08_22_T2.py.txt)

[inputs/quest/quest3_thiophene_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_thiophene_m08_22.py.txt)

[inputs/quest/quest3_thiophene_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_thiophene_m08_44.py.txt)

[inputs/quest/quest3_thiophene_m08_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_thiophene_m08_44_T1.py.txt)

[inputs/quest/quest3_thiophene_m08_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_thiophene_m08_44_T2.py.txt)

[inputs/quest/quest3_thiophene_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_thiophene_m08_66.py.txt)

[inputs/quest/quest3_thiophene_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_thiophene_m08_88.py.txt)

[inputs/quest/quest3_thiophene_wb_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_thiophene_wb_22_T2.py.txt)

[inputs/quest/quest3_thiophene_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_thiophene_wb_22.py.txt)

[inputs/quest/quest3_thiophene_wb_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_thiophene_wb_22_T1.py.txt)

[inputs/quest/quest3_thiophene_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_thiophene_wb_44.py.txt)

[inputs/quest/quest3_thiophene_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_thiophene_wb_44_S2.py.txt)

[inputs/quest/quest3_thiophene_wb_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_thiophene_wb_44_T1.py.txt)

[inputs/quest/quest3_thiophene_wb_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_thiophene_wb_44_T2.py.txt)

[inputs/quest/quest3_thiophene_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_thiophene_wb_66.py.txt)

[inputs/quest/quest3_thiophene_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_thiophene_wb_88.py.txt)
