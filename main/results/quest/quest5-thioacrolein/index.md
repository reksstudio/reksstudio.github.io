# thioacrolein — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest5-thioacrolein/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# thioacrolein

QUEST5: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, T1: order in the TBE list of QUEST5.

[S1](#s1) · [T1](#t1) · [Orbitals](#orbitals)

![thioacrolein: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_thioacrolein.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* S

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: A′′ 2.11 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 1.875 | −0.235 | A′′ | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **2.210** | **+0.100** | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 2.520 | +0.410 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 2.566 | +0.456 | A′′ | n→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **2.080** | **−0.030** | A′′ | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s1) | 2.055 | −0.055 | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 2.654 | +0.544 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 2.591 | +0.481 | A′′ | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 1.939 | −0.171 | A′′ | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **2.216** | **+0.106** | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 2.565 | +0.455 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 2.454 | +0.344 | A′′ | n→π<sup>\*</sup> |

### T1 {#t1}

TBE: A′′ 1.91 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 1.575 | −0.335 | A′′ | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **1.883** | **−0.027** | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 2.267 | +0.357 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 2.263 | +0.353 | A′′ | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 1.778 | −0.132 | A′′ | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **1.890** | **−0.020** | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 2.409 | +0.499 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 2.270 | +0.360 | A′′ | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 1.637 | −0.273 | A′′ | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **1.891** | **−0.019** | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 2.307 | +0.397 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 2.151 | +0.241 | A′′ | n→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; S coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_bh_22.py.txt)

(a, b)

![thioacrolein, BH\&HLYP (2,2), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/bh_22_20A.svg)**b** 20A · 0.0000\
−0.2034 · π

![thioacrolein, BH\&HLYP (2,2), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/bh_22_19A.svg)**a** 19A · 2.0000\
−0.3118 · σ

### BH\&HLYP, (4,4)

**S1**, **T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_bh_44.py.txt)

(a, d)

![thioacrolein, BH\&HLYP (4,4), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/bh_44_21A.svg)**d** 21A · 0.0000\
−0.0805 · π

![thioacrolein, BH\&HLYP (4,4), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/bh_44_18A.svg)**a** 18A · 2.0000\
−0.3275 · π

(b, c)

![thioacrolein, BH\&HLYP (4,4), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/bh_44_20A.svg)**c** 20A · 0.0000\
−0.2177 · π

![thioacrolein, BH\&HLYP (4,4), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/bh_44_19A.svg)**b** 19A · 2.0000\
−0.3223 · σ

### BH\&HLYP, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_bh_66.py.txt)

(a, f)

![thioacrolein, BH\&HLYP (6,6), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/bh_66_22A.svg)**f** 22A · 0.0000\
−0.0836 · σ<sup>f</sup>

![thioacrolein, BH\&HLYP (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/bh_66_17A.svg)**a** 17A · 2.0000\
−0.4308 · π

(b, e)

![thioacrolein, BH\&HLYP (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/bh_66_21A.svg)**e** 21A · 0.0000\
−0.0944 · π

![thioacrolein, BH\&HLYP (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/bh_66_18A.svg)**b** 18A · 2.0000\
−0.3438 · π

(c, d)

![thioacrolein, BH\&HLYP (6,6), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/bh_66_20A.svg)**d** 20A · 0.0000\
−0.1974 · π

![thioacrolein, BH\&HLYP (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/bh_66_19A.svg)**c** 19A · 2.0000\
−0.3191 · σ

### BH\&HLYP, (8,8)

S1, T1

SA: PPS1, OSS8 (d→f); triplet configuration T_PPS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_bh_88.py.txt)

(a, h)

![thioacrolein, BH\&HLYP (8,8), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/bh_88_23A.svg)**h** 23A · 0.0000\
−0.0922 · σ<sup>f</sup>

![thioacrolein, BH\&HLYP (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/bh_88_16A.svg)**a** 16A · 2.0000\
−0.4621 · σ

(b, g)

![thioacrolein, BH\&HLYP (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/bh_88_20A.svg)**g** 20A · 0.0000\
−0.2735 · π

![thioacrolein, BH\&HLYP (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/bh_88_17A.svg)**b** 17A · 2.0000\
−0.4283 · π

(c, f)

![thioacrolein, BH\&HLYP (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/bh_88_21A.svg)**f** 21A · 0.0000\
−0.2556 · π

![thioacrolein, BH\&HLYP (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/bh_88_18A.svg)**c** 18A · 2.0000\
−0.3408 · π

(d, e)

![thioacrolein, BH\&HLYP (8,8), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/bh_88_22A.svg)**e** 22A · 0.0000\
−0.1403 · σ

![thioacrolein, BH\&HLYP (8,8), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/bh_88_19A.svg)**d** 19A · 2.0000\
−0.3388 · σ

### M08-SO, (2,2)

**S1**, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_m08_22.py.txt)

(a, b)

![thioacrolein, M08-SO (2,2), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/m08_22_20A.svg)**b** 20A · 0.0000\
−0.2120 · π

![thioacrolein, M08-SO (2,2), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/m08_22_19A.svg)**a** 19A · 2.0000\
−0.3189 · σ

### M08-SO, (4,4)

S1

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_m08_44_S1.py.txt)

(a, d)

![thioacrolein, M08-SO (4,4), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/m08_44_S1_21A.svg)**d** 21A · 0.0000\
−0.1327 · π

![thioacrolein, M08-SO (4,4), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/m08_44_S1_18A.svg)**a** 18A · 2.0000\
−0.3557 · π

(b, c)

![thioacrolein, M08-SO (4,4), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/m08_44_S1_20A.svg)**c** 20A · 0.0000\
−0.2233 · π

![thioacrolein, M08-SO (4,4), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/m08_44_S1_19A.svg)**b** 19A · 2.0000\
−0.3287 · σ

**T1**

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_m08_44.py.txt)

(a, d)

![thioacrolein, M08-SO (4,4), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/m08_44_21A.svg)**d** 21A · 0.0000\
−0.1315 · π

![thioacrolein, M08-SO (4,4), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/m08_44_18A.svg)**a** 18A · 2.0000\
−0.3614 · π

(b, c)

![thioacrolein, M08-SO (4,4), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/m08_44_20A.svg)**c** 20A · 0.0000\
−0.2261 · π

![thioacrolein, M08-SO (4,4), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/m08_44_19A.svg)**b** 19A · 2.0000\
−0.3218 · σ

### M08-SO, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_m08_66.py.txt)

(a, f)

![thioacrolein, M08-SO (6,6), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/m08_66_22A.svg)**f** 22A · 0.0000\
−0.0946 · σ<sup>f</sup>

![thioacrolein, M08-SO (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/m08_66_17A.svg)**a** 17A · 2.0000\
−0.4426 · π

(b, e)

![thioacrolein, M08-SO (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/m08_66_21A.svg)**e** 21A · 0.0000\
−0.1101 · π

![thioacrolein, M08-SO (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/m08_66_18A.svg)**b** 18A · 2.0000\
−0.3549 · π

(c, d)

![thioacrolein, M08-SO (6,6), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/m08_66_20A.svg)**d** 20A · 0.0000\
−0.2103 · π

![thioacrolein, M08-SO (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/m08_66_19A.svg)**c** 19A · 2.0000\
−0.3298 · σ

### M08-SO, (8,8)

S1, T1

SA: PPS1, OSS8 (d→f); triplet configuration T_PPS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_m08_88.py.txt)

(a, h)

![thioacrolein, M08-SO (8,8), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/m08_88_23A.svg)**h** 23A · 0.0000\
−0.1036 · σ<sup>f</sup>

![thioacrolein, M08-SO (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/m08_88_16A.svg)**a** 16A · 2.0000\
−0.4602 · σ

(b, g)

![thioacrolein, M08-SO (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/m08_88_20A.svg)**g** 20A · 0.0000\
−0.2802 · π

![thioacrolein, M08-SO (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/m08_88_17A.svg)**b** 17A · 2.0000\
−0.4372 · π

(c, f)

![thioacrolein, M08-SO (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/m08_88_21A.svg)**f** 21A · 0.0006\
−0.2634 · π

![thioacrolein, M08-SO (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/m08_88_18A.svg)**c** 18A · 1.9994\
−0.3539 · π

(d, e)

![thioacrolein, M08-SO (8,8), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/m08_88_22A.svg)**e** 22A · 0.0000\
−0.1502 · σ

![thioacrolein, M08-SO (8,8), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/m08_88_19A.svg)**d** 19A · 2.0000\
−0.3448 · σ

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_wb_22.py.txt)

(a, b)

![thioacrolein, ωB97X (2,2), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/wb_22_20A.svg)**b** 20A · 0.0000\
−0.2488 · π

![thioacrolein, ωB97X (2,2), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/wb_22_19A.svg)**a** 19A · 2.0000\
−0.3578 · σ

### ωB97X, (4,4)

**S1**, **T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_wb_44.py.txt)

(a, d)

![thioacrolein, ωB97X (4,4), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/wb_44_21A.svg)**d** 21A · 0.0000\
−0.1290 · π

![thioacrolein, ωB97X (4,4), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/wb_44_18A.svg)**a** 18A · 2.0000\
−0.3777 · π

(b, c)

![thioacrolein, ωB97X (4,4), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/wb_44_20A.svg)**c** 20A · 0.0000\
−0.2610 · π

![thioacrolein, ωB97X (4,4), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/wb_44_19A.svg)**b** 19A · 2.0000\
−0.3655 · σ

### ωB97X, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_wb_66.py.txt)

(a, f)

![thioacrolein, ωB97X (6,6), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/wb_66_22A.svg)**f** 22A · 0.0000\
−0.1084 · σ<sup>f</sup>

![thioacrolein, ωB97X (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/wb_66_17A.svg)**a** 17A · 2.0000\
−0.4826 · π

(b, e)

![thioacrolein, ωB97X (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/wb_66_21A.svg)**e** 21A · 0.0000\
−0.1357 · π

![thioacrolein, ωB97X (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/wb_66_18A.svg)**b** 18A · 2.0000\
−0.3913 · π

(c, d)

![thioacrolein, ωB97X (6,6), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/wb_66_20A.svg)**d** 20A · 0.0000\
−0.2448 · π

![thioacrolein, ωB97X (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/wb_66_19A.svg)**c** 19A · 2.0000\
−0.3638 · σ

### ωB97X, (8,8)

S1, T1

SA: PPS1, OSS8 (d→f); triplet configuration T_PPS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_wb_88.py.txt)

(a, h)

![thioacrolein, ωB97X (8,8), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/wb_88_23A.svg)**h** 23A · 0.0000\
−0.1217 · σ<sup>f</sup>

![thioacrolein, ωB97X (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/wb_88_16A.svg)**a** 16A · 2.0000\
−0.4998 · σ

(b, g)

![thioacrolein, ωB97X (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/wb_88_20A.svg)**g** 20A · 0.0000\
−0.3159 · π

![thioacrolein, ωB97X (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/wb_88_17A.svg)**b** 17A · 2.0000\
−0.4761 · π

(c, f)

![thioacrolein, ωB97X (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/wb_88_21A.svg)**f** 21A · 0.0020\
−0.2992 · π

![thioacrolein, ωB97X (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/wb_88_18A.svg)**c** 18A · 1.9980\
−0.3932 · π

(d, e)

![thioacrolein, ωB97X (8,8), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/wb_88_22A.svg)**e** 22A · 0.0000\
−0.1801 · σ

![thioacrolein, ωB97X (8,8), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_thioacrolein/wb_88_19A.svg)**d** 19A · 2.0000\
−0.3829 · σ

[← streptocyanine-C5](https://reksstudio.github.io/main/results/quest/quest5-strepto-c5/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest5-thioacrolein) · [aminobenzonitrile →](https://reksstudio.github.io/main/results/quest/quest6-aminobenzonitrile/index.md)

## Linked files

[inputs/quest/quest5_thioacrolein_bh_22.py](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_bh_22.py.txt)

[inputs/quest/quest5_thioacrolein_bh_44.py](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_bh_44.py.txt)

[inputs/quest/quest5_thioacrolein_bh_66.py](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_bh_66.py.txt)

[inputs/quest/quest5_thioacrolein_bh_88.py](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_bh_88.py.txt)

[inputs/quest/quest5_thioacrolein_m08_22.py](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_m08_22.py.txt)

[inputs/quest/quest5_thioacrolein_m08_44_S1.py](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_m08_44_S1.py.txt)

[inputs/quest/quest5_thioacrolein_m08_44.py](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_m08_44.py.txt)

[inputs/quest/quest5_thioacrolein_m08_66.py](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_m08_66.py.txt)

[inputs/quest/quest5_thioacrolein_m08_88.py](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_m08_88.py.txt)

[inputs/quest/quest5_thioacrolein_wb_22.py](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_wb_22.py.txt)

[inputs/quest/quest5_thioacrolein_wb_44.py](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_wb_44.py.txt)

[inputs/quest/quest5_thioacrolein_wb_66.py](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_wb_66.py.txt)

[inputs/quest/quest5_thioacrolein_wb_88.py](https://reksstudio.github.io/inputs/quest/quest5_thioacrolein_wb_88.py.txt)
