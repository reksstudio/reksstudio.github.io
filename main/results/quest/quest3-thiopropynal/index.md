# thiopropynal — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-thiopropynal/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# thiopropynal

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, T1: order in the TBE list of QUEST3.

[S1](#s1) · [T1](#t1) · [Orbitals](#orbitals)

![thiopropynal: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_thiopropynal.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* S

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: A′′ 2.03 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 1.721 | −0.309 | A′′ | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **2.000** | **−0.030** | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 1.842 | −0.188 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.695 | +2.665 | A′′ | n→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **1.960** | **−0.070** | A′′ | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 2.110 | +0.080 | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 2.142 | +0.112 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 4.904 | +2.874 | A′′ | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 1.806 | −0.224 | A′′ | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **2.047** | **+0.017** | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 1.917 | −0.113 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 4.805 | +2.775 | A′′ | n→π<sup>\*</sup> |

### T1 {#t1}

TBE: A′′ 1.80 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 1.393 | −0.407 | A′′ | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44-t1) | **1.843** | **+0.043** | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 1.503 | −0.297 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.508 | +2.708 | A′′ | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 1.626 | −0.174 | A′′ | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 1.768 | −0.032 | A′′ | n→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **1.795** | **−0.005** | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 4.650 | +2.850 | A′′ | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 1.478 | −0.322 | A′′ | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-t1) | **1.894** | **+0.094** | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 1.577 | −0.223 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 4.588 | +2.788 | A′′ | n→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; S coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_bh_22.py.txt)

(a, b)

![thiopropynal, BH\&HLYP (2,2), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/bh_22_19A.svg)**b** 19A · 0.0000\
−0.2230 · π

![thiopropynal, BH\&HLYP (2,2), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/bh_22_18A.svg)**a** 18A · 2.0000\
−0.3249 · σ

### BH\&HLYP, (4,4)

**S1**

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_bh_44.py.txt)

(a, d)

![thiopropynal, BH\&HLYP (4,4), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/bh_44_20A.svg)**d** 20A · 0.0000\
−0.1045 · σ

![thiopropynal, BH\&HLYP (4,4), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/bh_44_16A.svg)**a** 16A · 2.0000\
−0.3581 · π

(b, c)

![thiopropynal, BH\&HLYP (4,4), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/bh_44_19A.svg)**c** 19A · 0.0000\
−0.2344 · π

![thiopropynal, BH\&HLYP (4,4), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/bh_44_18A.svg)**b** 18A · 2.0000\
−0.3300 · σ

**T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_bh_44_T1.py.txt)

(a, d)

![thiopropynal, BH\&HLYP (4,4), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/bh_44_T1_20A.svg)**d** 20A · 0.0000\
−0.1058 · σ

![thiopropynal, BH\&HLYP (4,4), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/bh_44_T1_17A.svg)**a** 17A · 2.0000\
−0.3534 · π

(b, c)

![thiopropynal, BH\&HLYP (4,4), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/bh_44_T1_19A.svg)**c** 19A · 0.0000\
−0.2375 · π

![thiopropynal, BH\&HLYP (4,4), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/bh_44_T1_18A.svg)**b** 18A · 2.0000\
−0.3253 · σ

### BH\&HLYP, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_bh_66.py.txt)

(a, f)

![thiopropynal, BH\&HLYP (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/bh_66_19A.svg)**f** 19A · 0.0000\
−0.2374 · π

![thiopropynal, BH\&HLYP (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/bh_66_18A.svg)**a** 18A · 2.0000\
−0.3271 · σ

(b, e)

![thiopropynal, BH\&HLYP (6,6), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/bh_66_20A.svg)**e** 20A · 0.0007\
−0.1568 · σ

![thiopropynal, BH\&HLYP (6,6), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/bh_66_16A.svg)**b** 16A · 1.9993\
−0.3699 · σ

(c, d)

![thiopropynal, BH\&HLYP (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/bh_66_21A.svg)**d** 21A · 0.0001\
−0.0997 · π

![thiopropynal, BH\&HLYP (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/bh_66_17A.svg)**c** 17A · 1.9999\
−0.3681 · π

### BH\&HLYP, (8,8)

S1, T1

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_bh_88.py.txt)

(a, h)

![thiopropynal, BH\&HLYP (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/bh_88_21A.svg)**h** 21A · 0.0000\
−0.1208 · σ<sup>f</sup>

![thiopropynal, BH\&HLYP (8,8), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/bh_88_13A.svg)**a** 13A · 2.0000\
−0.5403 · σ

(b, g)

![thiopropynal, BH\&HLYP (8,8), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/bh_88_22A.svg)**g** 22A · 0.0000\
−0.0790 · π

![thiopropynal, BH\&HLYP (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/bh_88_16A.svg)**b** 16A · 2.0000\
−0.4489 · π

(c, f)

![thiopropynal, BH\&HLYP (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/bh_88_20A.svg)**f** 20A · 0.0000\
−0.1276 · σ<sup>f</sup>

![thiopropynal, BH\&HLYP (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/bh_88_15A.svg)**c** 15A · 2.0000\
−0.4608 · σ

(d, e)

![thiopropynal, BH\&HLYP (8,8), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/bh_88_19A.svg)**e** 19A · 0.0008\
−0.2199 · π

![thiopropynal, BH\&HLYP (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/bh_88_17A.svg)**d** 17A · 1.9992\
−0.3600 · π

### M08-SO, (2,2)

**S1**, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_m08_22.py.txt)

(a, b)

![thiopropynal, M08-SO (2,2), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/m08_22_19A.svg)**b** 19A · 0.0000\
−0.2294 · π

![thiopropynal, M08-SO (2,2), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/m08_22_18A.svg)**a** 18A · 2.0000\
−0.3309 · σ

### M08-SO, (4,4)

S1, T1

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_m08_44.py.txt)

(a, d)

![thiopropynal, M08-SO (4,4), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/m08_44_20A.svg)**d** 20A · 0.0000\
−0.1171 · σ

![thiopropynal, M08-SO (4,4), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/m08_44_16A.svg)**a** 16A · 2.0000\
−0.3617 · π

(b, c)

![thiopropynal, M08-SO (4,4), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/m08_44_19A.svg)**c** 19A · 0.0000\
−0.2390 · π

![thiopropynal, M08-SO (4,4), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/m08_44_18A.svg)**b** 18A · 2.0000\
−0.3433 · σ

### M08-SO, (6,6)

S1, **T1**

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_m08_66.py.txt)

(a, f)

![thiopropynal, M08-SO (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/m08_66_19A.svg)**f** 19A · 0.0000\
−0.2440 · π

![thiopropynal, M08-SO (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/m08_66_18A.svg)**a** 18A · 2.0000\
−0.3338 · σ

(b, e)

![thiopropynal, M08-SO (6,6), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/m08_66_20A.svg)**e** 20A · 0.0001\
−0.1686 · σ

![thiopropynal, M08-SO (6,6), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/m08_66_16A.svg)**b** 16A · 1.9999\
−0.3797 · σ

(c, d)

![thiopropynal, M08-SO (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/m08_66_21A.svg)**d** 21A · 0.0000\
−0.1119 · π

![thiopropynal, M08-SO (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/m08_66_17A.svg)**c** 17A · 2.0000\
−0.3769 · π

### M08-SO, (8,8)

S1, T1

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_m08_88.py.txt)

(a, h)

![thiopropynal, M08-SO (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/m08_88_21A.svg)**h** 21A · 0.0000\
−0.1321 · σ<sup>f</sup>

![thiopropynal, M08-SO (8,8), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/m08_88_13A.svg)**a** 13A · 2.0000\
−0.5424 · σ

(b, g)

![thiopropynal, M08-SO (8,8), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/m08_88_22A.svg)**g** 22A · 0.0000\
−0.0965 · π

![thiopropynal, M08-SO (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/m08_88_16A.svg)**b** 16A · 2.0000\
−0.4601 · π

(c, f)

![thiopropynal, M08-SO (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/m08_88_20A.svg)**f** 20A · 0.0000\
−0.1389 · σ<sup>f</sup>

![thiopropynal, M08-SO (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/m08_88_15A.svg)**c** 15A · 2.0000\
−0.4611 · σ

(d, e)

![thiopropynal, M08-SO (8,8), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/m08_88_19A.svg)**e** 19A · 0.0002\
−0.2291 · π

![thiopropynal, M08-SO (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/m08_88_17A.svg)**d** 17A · 1.9998\
−0.3677 · π

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_wb_22.py.txt)

(a, b)

![thiopropynal, ωB97X (2,2), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/wb_22_19A.svg)**b** 19A · 0.0000\
−0.2674 · π

![thiopropynal, ωB97X (2,2), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/wb_22_18A.svg)**a** 18A · 2.0000\
−0.3707 · σ

### ωB97X, (4,4)

**S1**

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_wb_44.py.txt)

(a, d)

![thiopropynal, ωB97X (4,4), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/wb_44_20A.svg)**d** 20A · 0.0000\
−0.1451 · σ

![thiopropynal, ωB97X (4,4), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/wb_44_16A.svg)**a** 16A · 2.0000\
−0.4074 · π

(b, c)

![thiopropynal, ωB97X (4,4), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/wb_44_19A.svg)**c** 19A · 0.0000\
−0.2774 · π

![thiopropynal, ωB97X (4,4), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/wb_44_18A.svg)**b** 18A · 2.0000\
−0.3754 · σ

**T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_wb_44_T1.py.txt)

(a, d)

![thiopropynal, ωB97X (4,4), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/wb_44_T1_20A.svg)**d** 20A · 0.0000\
−0.1468 · σ

![thiopropynal, ωB97X (4,4), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/wb_44_T1_17A.svg)**a** 17A · 2.0000\
−0.4018 · π

(b, c)

![thiopropynal, ωB97X (4,4), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/wb_44_T1_19A.svg)**c** 19A · 0.0000\
−0.2807 · π

![thiopropynal, ωB97X (4,4), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/wb_44_T1_18A.svg)**b** 18A · 2.0000\
−0.3707 · σ

### ωB97X, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_wb_66.py.txt)

(a, f)

![thiopropynal, ωB97X (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/wb_66_19A.svg)**f** 19A · 0.0000\
−0.2810 · π

![thiopropynal, ωB97X (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/wb_66_18A.svg)**a** 18A · 2.0000\
−0.3727 · σ

(b, e)

![thiopropynal, ωB97X (6,6), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/wb_66_20A.svg)**e** 20A · 0.0003\
−0.1975 · σ

![thiopropynal, ωB97X (6,6), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/wb_66_16A.svg)**b** 16A · 1.9997\
−0.4171 · σ

(c, d)

![thiopropynal, ωB97X (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/wb_66_21A.svg)**d** 21A · 0.0000\
−0.1416 · π

![thiopropynal, ωB97X (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/wb_66_17A.svg)**c** 17A · 2.0000\
−0.4157 · π

### ωB97X, (8,8)

S1, T1

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_wb_88.py.txt)

(a, h)

![thiopropynal, ωB97X (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/wb_88_20A.svg)**h** 20A · 0.0000\
−0.1566 · σ

![thiopropynal, ωB97X (8,8), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/wb_88_13A.svg)**a** 13A · 2.0000\
−0.5822 · σ

(b, g)

![thiopropynal, ωB97X (8,8), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/wb_88_22A.svg)**g** 22A · 0.0000\
−0.1202 · π

![thiopropynal, ωB97X (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/wb_88_15A.svg)**b** 15A · 2.0000\
−0.5006 · π

(c, f)

![thiopropynal, ωB97X (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/wb_88_21A.svg)**f** 21A · 0.0000\
−0.1565 · σ<sup>f</sup>

![thiopropynal, ωB97X (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/wb_88_16A.svg)**c** 16A · 2.0000\
−0.4962 · σ

(d, e)

![thiopropynal, ωB97X (8,8), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/wb_88_19A.svg)**e** 19A · 0.0007\
−0.2642 · π

![thiopropynal, ωB97X (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thiopropynal/wb_88_17A.svg)**d** 17A · 1.9993\
−0.4063 · π

[← thiophene](https://reksstudio.github.io/main/results/quest/quest3-thiophene/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-thiopropynal) · [triazine →](https://reksstudio.github.io/main/results/quest/quest3-triazine/index.md)

## Linked files

[inputs/quest/quest3_thiopropynal_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_bh_22.py.txt)

[inputs/quest/quest3_thiopropynal_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_bh_44.py.txt)

[inputs/quest/quest3_thiopropynal_bh_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_bh_44_T1.py.txt)

[inputs/quest/quest3_thiopropynal_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_bh_66.py.txt)

[inputs/quest/quest3_thiopropynal_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_bh_88.py.txt)

[inputs/quest/quest3_thiopropynal_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_m08_22.py.txt)

[inputs/quest/quest3_thiopropynal_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_m08_44.py.txt)

[inputs/quest/quest3_thiopropynal_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_m08_66.py.txt)

[inputs/quest/quest3_thiopropynal_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_m08_88.py.txt)

[inputs/quest/quest3_thiopropynal_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_wb_22.py.txt)

[inputs/quest/quest3_thiopropynal_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_wb_44.py.txt)

[inputs/quest/quest3_thiopropynal_wb_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_wb_44_T1.py.txt)

[inputs/quest/quest3_thiopropynal_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_wb_66.py.txt)

[inputs/quest/quest3_thiopropynal_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_thiopropynal_wb_88.py.txt)
