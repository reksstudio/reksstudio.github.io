# streptocyanine-C5 — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest5-strepto-c5/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# streptocyanine-C5

QUEST5: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, T1: order in the TBE list of QUEST5.

[S1](#s1) · [T1](#t1) · [Orbitals](#orbitals)

![streptocyanine-C5: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_strepto-c5.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>2</sub> 3.64 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 3.853 | +0.213 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s1) | 3.903 | +0.263 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **3.631** | **−0.009** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 3.750 | +0.110 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 3.970 | +0.330 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 4.015 | +0.375 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **3.871** | **+0.231** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 3.979 | +0.339 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 4.135 | +0.495 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 4.167 | +0.527 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **3.955** | **+0.315** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 4.053 | +0.413 | B<sub>2</sub> | π→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>2</sub> 2.47 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 2.341 | −0.129 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **2.467** | **−0.003** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-t1) | 2.462 | −0.008 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-t1) | 2.500 | +0.030 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 2.394 | −0.076 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **2.483** | **+0.013** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 2.492 | +0.022 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-t1) | 2.554 | +0.084 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 2.401 | −0.069 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-t1) | 2.486 | +0.016 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66-t1) | **2.471** | **+0.001** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-t1) | 2.570 | +0.100 | B<sub>2</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_bh_22.py.txt)

(a, b)

![streptocyanine-C5, BH\&HLYP (2,2), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_22_27A.svg)**b** 27A · 0.0002\
−0.2865 · π

![streptocyanine-C5, BH\&HLYP (2,2), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_22_26A.svg)**a** 26A · 1.9998\
−0.4147 · π

### BH\&HLYP, (4,4)

S1

SA: PPS1, OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_bh_44_S1.py.txt)

(a, d)

![streptocyanine-C5, BH\&HLYP (4,4), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_44_S1_27A.svg)**d** 27A · 0.0000\
−0.3155 · π

![streptocyanine-C5, BH\&HLYP (4,4), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_44_S1_25A.svg)**a** 25A · 2.0000\
−0.5258 · π

(b, c)

![streptocyanine-C5, BH\&HLYP (4,4), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_44_S1_28A.svg)**c** 28A · 0.0000\
−0.2401 · π

![streptocyanine-C5, BH\&HLYP (4,4), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_44_S1_26A.svg)**b** 26A · 2.0000\
−0.4256 · π

**T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_bh_44.py.txt)

(a, d)

![streptocyanine-C5, BH\&HLYP (4,4), T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_44_28A.svg)**d** 28A · 0.0000\
−0.2071 · π

![streptocyanine-C5, BH\&HLYP (4,4), T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_44_25A.svg)**a** 25A · 2.0000\
−0.5256 · π

(b, c)

![streptocyanine-C5, BH\&HLYP (4,4), T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_44_27A.svg)**c** 27A · 0.0001\
−0.3099 · π

![streptocyanine-C5, BH\&HLYP (4,4), T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_44_26A.svg)**b** 26A · 1.9999\
−0.4184 · π

### BH\&HLYP, (6,6)

**S1**

SA: PPS1, OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_bh_66.py.txt)

(a, f)

![streptocyanine-C5, BH\&HLYP (6,6), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_66_28A.svg)**f** 28A · 0.0000\
−0.2878 · π

![streptocyanine-C5, BH\&HLYP (6,6), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_66_22A.svg)**a** 22A · 2.0000\
−0.6136 · π

(b, e)

![streptocyanine-C5, BH\&HLYP (6,6), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_66_27A.svg)**e** 27A · 0.0000\
−0.3244 · π

![streptocyanine-C5, BH\&HLYP (6,6), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_66_25A.svg)**b** 25A · 2.0000\
−0.5354 · π

(c, d)

![streptocyanine-C5, BH\&HLYP (6,6), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_66_29A.svg)**d** 29A · 0.0000\
−0.2271 · π

![streptocyanine-C5, BH\&HLYP (6,6), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_66_26A.svg)**c** 26A · 2.0000\
−0.4273 · π

T1

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_bh_66_T1.py.txt)

(a, f)

![streptocyanine-C5, BH\&HLYP (6,6), T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_66_T1_28A.svg)**f** 28A · 0.0000\
−0.2019 · π

![streptocyanine-C5, BH\&HLYP (6,6), T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_66_T1_23A.svg)**a** 23A · 2.0000\
−0.6047 · π

(b, e)

![streptocyanine-C5, BH\&HLYP (6,6), T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_66_T1_27A.svg)**e** 27A · 0.0000\
−0.2940 · π

![streptocyanine-C5, BH\&HLYP (6,6), T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_66_T1_25A.svg)**b** 25A · 2.0000\
−0.5160 · π

(c, d)

![streptocyanine-C5, BH\&HLYP (6,6), T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_66_T1_29A.svg)**d** 29A · 0.0000\
−0.1873 · π

![streptocyanine-C5, BH\&HLYP (6,6), T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_66_T1_26A.svg)**c** 26A · 2.0000\
−0.4176 · π

### BH\&HLYP, (8,8)

S1

SA: PPS1, OSS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_bh_88.py.txt)

(a, h)

![streptocyanine-C5, BH\&HLYP (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_88_30A.svg)**h** 30A · 0.0000\
−0.1694 · σ<sup>f</sup>

![streptocyanine-C5, BH\&HLYP (8,8), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_88_19A.svg)**a** 19A · 2.0000\
−0.6785 · σ

(b, g)

![streptocyanine-C5, BH\&HLYP (8,8), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_88_27A.svg)**g** 27A · 0.0000\
−0.3683 · π

![streptocyanine-C5, BH\&HLYP (8,8), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_88_22A.svg)**b** 22A · 2.0000\
−0.6222 · π

(c, f)

![streptocyanine-C5, BH\&HLYP (8,8), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_88_28A.svg)**f** 28A · 0.0000\
−0.3642 · π

![streptocyanine-C5, BH\&HLYP (8,8), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_88_25A.svg)**c** 25A · 2.0000\
−0.5387 · π

(d, e)

![streptocyanine-C5, BH\&HLYP (8,8), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_88_29A.svg)**e** 29A · 0.0000\
−0.3066 · π

![streptocyanine-C5, BH\&HLYP (8,8), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_88_26A.svg)**d** 26A · 2.0000\
−0.4397 · π

T1

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_bh_88_T1.py.txt)

(a, h)

![streptocyanine-C5, BH\&HLYP (8,8), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_88_T1_30A.svg)**h** 30A · 0.0000\
−0.1657 · σ<sup>f</sup>

![streptocyanine-C5, BH\&HLYP (8,8), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_88_T1_19A.svg)**a** 19A · 2.0000\
−0.6750 · σ

(b, g)

![streptocyanine-C5, BH\&HLYP (8,8), T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_88_T1_28A.svg)**g** 28A · 0.0000\
−0.2221 · π

![streptocyanine-C5, BH\&HLYP (8,8), T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_88_T1_23A.svg)**b** 23A · 2.0000\
−0.6174 · π

(c, f)

![streptocyanine-C5, BH\&HLYP (8,8), T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_88_T1_27A.svg)**f** 27A · 0.0000\
−0.3068 · π

![streptocyanine-C5, BH\&HLYP (8,8), T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_88_T1_25A.svg)**c** 25A · 2.0000\
−0.5299 · π

(d, e)

![streptocyanine-C5, BH\&HLYP (8,8), T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_88_T1_29A.svg)**e** 29A · 0.0000\
−0.2167 · π

![streptocyanine-C5, BH\&HLYP (8,8), T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/bh_88_T1_26A.svg)**d** 26A · 2.0000\
−0.4269 · π

### M08-SO, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_m08_22.py.txt)

(a, b)

![streptocyanine-C5, M08-SO (2,2), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_22_27A.svg)**b** 27A · 0.0003\
−0.2972 · π

![streptocyanine-C5, M08-SO (2,2), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_22_26A.svg)**a** 26A · 1.9997\
−0.4263 · π

### M08-SO, (4,4)

S1, **T1**

SA: PPS1, OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_m08_44.py.txt)

(a, d)

![streptocyanine-C5, M08-SO (4,4), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_44_27A.svg)**d** 27A · 0.0000\
−0.3252 · π

![streptocyanine-C5, M08-SO (4,4), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_44_25A.svg)**a** 25A · 2.0000\
−0.5400 · π

(b, c)

![streptocyanine-C5, M08-SO (4,4), S1 T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_44_28A.svg)**c** 28A · 0.0000\
−0.2534 · π

![streptocyanine-C5, M08-SO (4,4), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_44_26A.svg)**b** 26A · 2.0000\
−0.4367 · π

### M08-SO, (6,6)

**S1**, T1

SA: PPS1, OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_m08_66.py.txt)

(a, f)

![streptocyanine-C5, M08-SO (6,6), S1 T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_66_28A.svg)**f** 28A · 0.0000\
−0.2994 · π

![streptocyanine-C5, M08-SO (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_66_21A.svg)**a** 21A · 2.0000\
−0.6248 · π

(b, e)

![streptocyanine-C5, M08-SO (6,6), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_66_27A.svg)**e** 27A · 0.0000\
−0.3339 · π

![streptocyanine-C5, M08-SO (6,6), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_66_25A.svg)**b** 25A · 2.0000\
−0.5514 · π

(c, d)

![streptocyanine-C5, M08-SO (6,6), S1 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_66_29A.svg)**d** 29A · 0.0000\
−0.2426 · π

![streptocyanine-C5, M08-SO (6,6), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_66_26A.svg)**c** 26A · 2.0000\
−0.4385 · π

### M08-SO, (8,8)

S1

SA: PPS1, OSS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_m08_88.py.txt)

(a, h)

![streptocyanine-C5, M08-SO (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_88_30A.svg)**h** 30A · 0.0000\
−0.1802 · σ<sup>f</sup>

![streptocyanine-C5, M08-SO (8,8), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_88_19A.svg)**a** 19A · 2.0000\
−0.6778 · σ

(b, g)

![streptocyanine-C5, M08-SO (8,8), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_88_27A.svg)**g** 27A · 0.0000\
−0.3771 · π

![streptocyanine-C5, M08-SO (8,8), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_88_22A.svg)**b** 22A · 2.0000\
−0.6330 · π

(c, f)

![streptocyanine-C5, M08-SO (8,8), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_88_28A.svg)**f** 28A · 0.0000\
−0.3722 · π

![streptocyanine-C5, M08-SO (8,8), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_88_25A.svg)**c** 25A · 2.0000\
−0.5545 · π

(d, e)

![streptocyanine-C5, M08-SO (8,8), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_88_29A.svg)**e** 29A · 0.0000\
−0.3205 · π

![streptocyanine-C5, M08-SO (8,8), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_88_26A.svg)**d** 26A · 2.0000\
−0.4504 · π

T1

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_m08_88_T1.py.txt)

(a, h)

![streptocyanine-C5, M08-SO (8,8), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_88_T1_30A.svg)**h** 30A · 0.0000\
−0.1755 · σ<sup>f</sup>

![streptocyanine-C5, M08-SO (8,8), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_88_T1_19A.svg)**a** 19A · 2.0000\
−0.6753 · σ

(b, g)

![streptocyanine-C5, M08-SO (8,8), T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_88_T1_28A.svg)**g** 28A · 0.0000\
−0.2403 · π

![streptocyanine-C5, M08-SO (8,8), T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_88_T1_23A.svg)**b** 23A · 2.0000\
−0.6309 · π

(c, f)

![streptocyanine-C5, M08-SO (8,8), T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_88_T1_27A.svg)**f** 27A · 0.0000\
−0.3219 · π

![streptocyanine-C5, M08-SO (8,8), T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_88_T1_25A.svg)**c** 25A · 2.0000\
−0.5439 · π

(d, e)

![streptocyanine-C5, M08-SO (8,8), T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_88_T1_29A.svg)**e** 29A · 0.0000\
−0.2352 · π

![streptocyanine-C5, M08-SO (8,8), T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/m08_88_T1_26A.svg)**d** 26A · 2.0000\
−0.4396 · π

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_wb_22.py.txt)

(a, b)

![streptocyanine-C5, ωB97X (2,2), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_22_27A.svg)**b** 27A · 0.0004\
−0.3230 · π

![streptocyanine-C5, ωB97X (2,2), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_22_26A.svg)**a** 26A · 1.9996\
−0.4583 · π

### ωB97X, (4,4)

S1

SA: PPS1, OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_wb_44.py.txt)

(a, d)

![streptocyanine-C5, ωB97X (4,4), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_44_27A.svg)**d** 27A · 0.0000\
−0.3561 · π

![streptocyanine-C5, ωB97X (4,4), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_44_25A.svg)**a** 25A · 2.0000\
−0.5723 · π

(b, c)

![streptocyanine-C5, ωB97X (4,4), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_44_28A.svg)**c** 28A · 0.0000\
−0.2774 · π

![streptocyanine-C5, ωB97X (4,4), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_44_26A.svg)**b** 26A · 2.0000\
−0.4691 · π

T1

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_wb_44_T1.py.txt)

(a, d)

![streptocyanine-C5, ωB97X (4,4), T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_44_T1_27A.svg)**d** 27A · 0.0000\
−0.3372 · π

![streptocyanine-C5, ωB97X (4,4), T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_44_T1_25A.svg)**a** 25A · 2.0000\
−0.5690 · π

(b, c)

![streptocyanine-C5, ωB97X (4,4), T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_44_T1_28A.svg)**c** 28A · 0.0000\
−0.2365 · π

![streptocyanine-C5, ωB97X (4,4), T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_44_T1_26A.svg)**b** 26A · 2.0000\
−0.4587 · π

### ωB97X, (6,6)

**S1**

SA: PPS1, OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_wb_66.py.txt)

(a, f)

![streptocyanine-C5, ωB97X (6,6), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_66_28A.svg)**f** 28A · 0.0000\
−0.3298 · π

![streptocyanine-C5, ωB97X (6,6), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_66_21A.svg)**a** 21A · 2.0000\
−0.6583 · π

(b, e)

![streptocyanine-C5, ωB97X (6,6), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_66_27A.svg)**e** 27A · 0.0000\
−0.3614 · π

![streptocyanine-C5, ωB97X (6,6), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_66_25A.svg)**b** 25A · 2.0000\
−0.5819 · π

(c, d)

![streptocyanine-C5, ωB97X (6,6), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_66_29A.svg)**d** 29A · 0.0000\
−0.2676 · π

![streptocyanine-C5, ωB97X (6,6), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_66_26A.svg)**c** 26A · 2.0000\
−0.4688 · π

**T1**

SA: PPS1, OSS6 (c→e); triplet configuration T_PPS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_wb_66_T1.py.txt)

(a, f)

![streptocyanine-C5, ωB97X (6,6), T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_66_T1_28A.svg)**f** 28A · 0.0000\
−0.3267 · π

![streptocyanine-C5, ωB97X (6,6), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_66_T1_21A.svg)**a** 21A · 2.0000\
−0.6538 · π

(b, e)

![streptocyanine-C5, ωB97X (6,6), T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_66_T1_27A.svg)**e** 27A · 0.0000\
−0.3571 · π

![streptocyanine-C5, ωB97X (6,6), T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_66_T1_25A.svg)**b** 25A · 2.0000\
−0.5785 · π

(c, d)

![streptocyanine-C5, ωB97X (6,6), T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_66_T1_29A.svg)**d** 29A · 0.0000\
−0.2674 · π

![streptocyanine-C5, ωB97X (6,6), T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_66_T1_26A.svg)**c** 26A · 2.0000\
−0.4739 · π

### ωB97X, (8,8)

S1

SA: PPS1, OSS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_wb_88.py.txt)

(a, h)

![streptocyanine-C5, ωB97X (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_88_30A.svg)**h** 30A · 0.0000\
−0.1780 · σ<sup>f</sup>

![streptocyanine-C5, ωB97X (8,8), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_88_19A.svg)**a** 19A · 2.0000\
−0.7142 · σ

(b, g)

![streptocyanine-C5, ωB97X (8,8), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_88_27A.svg)**g** 27A · 0.0000\
−0.4123 · π

![streptocyanine-C5, ωB97X (8,8), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_88_21A.svg)**b** 21A · 2.0000\
−0.6671 · π

(c, f)

![streptocyanine-C5, ωB97X (8,8), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_88_28A.svg)**f** 28A · 0.0000\
−0.4012 · π

![streptocyanine-C5, ωB97X (8,8), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_88_25A.svg)**c** 25A · 2.0000\
−0.5839 · π

(d, e)

![streptocyanine-C5, ωB97X (8,8), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_88_29A.svg)**e** 29A · 0.0000\
−0.3481 · π

![streptocyanine-C5, ωB97X (8,8), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_88_26A.svg)**d** 26A · 2.0000\
−0.4815 · π

T1

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_wb_88_T1.py.txt)

(a, h)

![streptocyanine-C5, ωB97X (8,8), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_88_T1_30A.svg)**h** 30A · 0.0000\
−0.1744 · σ<sup>f</sup>

![streptocyanine-C5, ωB97X (8,8), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_88_T1_19A.svg)**a** 19A · 2.0000\
−0.7101 · σ

(b, g)

![streptocyanine-C5, ωB97X (8,8), T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_88_T1_28A.svg)**g** 28A · 0.0000\
−0.2619 · π

![streptocyanine-C5, ωB97X (8,8), T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_88_T1_23A.svg)**b** 23A · 2.0000\
−0.6653 · π

(c, f)

![streptocyanine-C5, ωB97X (8,8), T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_88_T1_27A.svg)**f** 27A · 0.0000\
−0.3487 · π

![streptocyanine-C5, ωB97X (8,8), T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_88_T1_25A.svg)**c** 25A · 2.0000\
−0.5781 · π

(d, e)

![streptocyanine-C5, ωB97X (8,8), T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_88_T1_29A.svg)**e** 29A · 0.0000\
−0.2602 · π

![streptocyanine-C5, ωB97X (8,8), T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c5/wb_88_T1_26A.svg)**d** 26A · 2.0000\
−0.4692 · π

[← streptocyanine-C3](https://reksstudio.github.io/main/results/quest/quest5-strepto-c3/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest5-strepto-c5) · [thioacrolein →](https://reksstudio.github.io/main/results/quest/quest5-thioacrolein/index.md)

## Linked files

[inputs/quest/quest5_strepto-c5_bh_22.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_bh_22.py.txt)

[inputs/quest/quest5_strepto-c5_bh_44_S1.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_bh_44_S1.py.txt)

[inputs/quest/quest5_strepto-c5_bh_44.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_bh_44.py.txt)

[inputs/quest/quest5_strepto-c5_bh_66.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_bh_66.py.txt)

[inputs/quest/quest5_strepto-c5_bh_66_T1.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_bh_66_T1.py.txt)

[inputs/quest/quest5_strepto-c5_bh_88.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_bh_88.py.txt)

[inputs/quest/quest5_strepto-c5_bh_88_T1.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_bh_88_T1.py.txt)

[inputs/quest/quest5_strepto-c5_m08_22.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_m08_22.py.txt)

[inputs/quest/quest5_strepto-c5_m08_44.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_m08_44.py.txt)

[inputs/quest/quest5_strepto-c5_m08_66.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_m08_66.py.txt)

[inputs/quest/quest5_strepto-c5_m08_88.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_m08_88.py.txt)

[inputs/quest/quest5_strepto-c5_m08_88_T1.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_m08_88_T1.py.txt)

[inputs/quest/quest5_strepto-c5_wb_22.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_wb_22.py.txt)

[inputs/quest/quest5_strepto-c5_wb_44.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_wb_44.py.txt)

[inputs/quest/quest5_strepto-c5_wb_44_T1.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_wb_44_T1.py.txt)

[inputs/quest/quest5_strepto-c5_wb_66.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_wb_66.py.txt)

[inputs/quest/quest5_strepto-c5_wb_66_T1.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_wb_66_T1.py.txt)

[inputs/quest/quest5_strepto-c5_wb_88.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_wb_88.py.txt)

[inputs/quest/quest5_strepto-c5_wb_88_T1.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c5_wb_88_T1.py.txt)
