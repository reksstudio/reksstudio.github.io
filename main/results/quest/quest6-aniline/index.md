# aniline — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest6-aniline/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# aniline

QUEST6: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1: order in the TBE list of QUEST6, which holds intramolecular charge-transfer states only; S1 is in general not the lowest singlet.

[S1](#s1) · [Orbitals](#orbitals)

![aniline: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_aniline.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state. q: charge moved between donor and acceptor.

### S1 {#s1}

TBE: A<sub>1</sub> 5.50 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character | q / e |
| - | - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 5.808 | +0.308 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.11 |
| | [(4,4)](#bh-44) | 5.598 | +0.098 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.09 |
| | [**(6,6)**](#bh-66) | **5.514** | **+0.014** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.12 |
| | [(8,8)](#bh-88) | 5.660 | +0.160 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.10 |
| M08-SO | [(2,2)](#m08-22) | 5.593 | +0.093 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.09 |
| | [(4,4)](#m08-44) | 5.364 | −0.136 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.07 |
| | [(6,6)](#m08-66) | 5.275 | −0.225 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.10 |
| | [**(8,8)**](#m08-88) | **5.466** | **−0.034** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.08 |
| ωB97X | [(2,2)](#wb-22) | 5.909 | +0.409 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.10 |
| | [(4,4)](#wb-44) | 5.640 | +0.140 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.09 |
| | [**(6,6)**](#wb-66) | **5.578** | **+0.078** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.11 |
| | [(8,8)](#wb-88) | 5.743 | +0.243 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.09 |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_aniline_bh_22.py.txt)

(a, b)

![aniline, BH\&HLYP (2,2), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/bh_22_26A.svg)**b** 26A · 0.0000\
−0.0602 · π

![aniline, BH\&HLYP (2,2), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/bh_22_25A.svg)**a** 25A · 2.0000\
−0.2515 · π

### BH\&HLYP, (4,4)

S1

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_aniline_bh_44.py.txt)

(a, d)

![aniline, BH\&HLYP (4,4), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/bh_44_26A.svg)**d** 26A · 0.0001\
−0.0758 · π

![aniline, BH\&HLYP (4,4), S1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/bh_44_24A.svg)**a** 24A · 1.9999\
−0.2958 · π

(b, c)

![aniline, BH\&HLYP (4,4), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/bh_44_27A.svg)**c** 27A · 0.0000\
−0.0658 · π

![aniline, BH\&HLYP (4,4), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/bh_44_25A.svg)**b** 25A · 2.0000\
−0.2538 · π

### BH\&HLYP, (6,6)

**S1**

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_aniline_bh_66.py.txt)

(a, f)

![aniline, BH\&HLYP (6,6), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/bh_66_28A.svg)**f** 28A · 0.0000\
−0.0297 · π<sup>f</sup>

![aniline, BH\&HLYP (6,6), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/bh_66_23A.svg)**a** 23A · 2.0000\
−0.3960 · π

(b, e)

![aniline, BH\&HLYP (6,6), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/bh_66_27A.svg)**e** 27A · 0.0001\
−0.0828 · π

![aniline, BH\&HLYP (6,6), S1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/bh_66_24A.svg)**b** 24A · 1.9999\
−0.3116 · π

(c, d)

![aniline, BH\&HLYP (6,6), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/bh_66_26A.svg)**d** 26A · 0.0001\
−0.1033 · π

![aniline, BH\&HLYP (6,6), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/bh_66_25A.svg)**c** 25A · 1.9999\
−0.2715 · π

### BH\&HLYP, (8,8)

S1

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_aniline_bh_88.py.txt)

(a, h)

![aniline, BH\&HLYP (8,8), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/bh_88_27A.svg)**h** 27A · 0.0000\
−0.0988 · σ<sup>f</sup>

![aniline, BH\&HLYP (8,8), S1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/bh_88_15A.svg)**a** 15A · 2.0000\
−0.6468 · σ

(b, g)

![aniline, BH\&HLYP (8,8), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/bh_88_32A.svg)**g** 32A · 0.0000\
0.0283 · π<sup>f</sup>

![aniline, BH\&HLYP (8,8), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/bh_88_23A.svg)**b** 23A · 2.0000\
−0.4067 · π

(c, f)

![aniline, BH\&HLYP (8,8), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/bh_88_28A.svg)**f** 28A · 0.0001\
−0.0866 · π

![aniline, BH\&HLYP (8,8), S1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/bh_88_24A.svg)**c** 24A · 1.9999\
−0.3183 · π

(d, e)

![aniline, BH\&HLYP (8,8), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/bh_88_26A.svg)**e** 26A · 0.0000\
−0.1431 · π

![aniline, BH\&HLYP (8,8), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/bh_88_25A.svg)**d** 25A · 2.0000\
−0.2833 · π

### M08-SO, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_aniline_m08_22.py.txt)

(a, b)

![aniline, M08-SO (2,2), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/m08_22_26A.svg)**b** 26A · 0.0000\
−0.0768 · π

![aniline, M08-SO (2,2), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/m08_22_25A.svg)**a** 25A · 2.0000\
−0.2659 · π

### M08-SO, (4,4)

S1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_aniline_m08_44.py.txt)

(a, d)

![aniline, M08-SO (4,4), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/m08_44_26A.svg)**d** 26A · 0.0000\
−0.1110 · π

![aniline, M08-SO (4,4), S1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/m08_44_24A.svg)**a** 24A · 2.0000\
−0.3161 · π

(b, c)

![aniline, M08-SO (4,4), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/m08_44_27A.svg)**c** 27A · 0.0000\
−0.0840 · π

![aniline, M08-SO (4,4), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/m08_44_25A.svg)**b** 25A · 2.0000\
−0.2702 · π

### M08-SO, (6,6)

S1

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_aniline_m08_66.py.txt)

(a, f)

![aniline, M08-SO (6,6), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/m08_66_28A.svg)**f** 28A · 0.0000\
−0.0452 · π<sup>f</sup>

![aniline, M08-SO (6,6), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/m08_66_23A.svg)**a** 23A · 2.0000\
−0.4097 · π

(b, e)

![aniline, M08-SO (6,6), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/m08_66_27A.svg)**e** 27A · 0.0000\
−0.1031 · π

![aniline, M08-SO (6,6), S1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/m08_66_24A.svg)**b** 24A · 2.0000\
−0.3286 · π

(c, d)

![aniline, M08-SO (6,6), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/m08_66_26A.svg)**d** 26A · 0.0000\
−0.1214 · π

![aniline, M08-SO (6,6), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/m08_66_25A.svg)**c** 25A · 2.0000\
−0.2873 · π

### M08-SO, (8,8)

**S1**

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_aniline_m08_88.py.txt)

(a, h)

![aniline, M08-SO (8,8), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/m08_88_28A.svg)**h** 28A · 0.0000\
−0.0986 · σ<sup>f</sup>

![aniline, M08-SO (8,8), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/m08_88_18A.svg)**a** 18A · 2.0000\
−0.5393 · σ

(b, g)

![aniline, M08-SO (8,8), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/m08_88_29A.svg)**g** 29A · 0.0000\
−0.0329 · π<sup>f</sup>

![aniline, M08-SO (8,8), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/m08_88_23A.svg)**b** 23A · 2.0000\
−0.4213 · π

(c, f)

![aniline, M08-SO (8,8), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/m08_88_27A.svg)**f** 27A · 0.0000\
−0.1173 · π

![aniline, M08-SO (8,8), S1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/m08_88_24A.svg)**c** 24A · 2.0000\
−0.3401 · π

(d, e)

![aniline, M08-SO (8,8), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/m08_88_26A.svg)**e** 26A · 0.0000\
−0.1743 · π

![aniline, M08-SO (8,8), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/m08_88_25A.svg)**d** 25A · 2.0000\
−0.2974 · π

### ωB97X, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_aniline_wb_22.py.txt)

(a, b)

![aniline, ωB97X (2,2), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/wb_22_26A.svg)**b** 26A · 0.0000\
−0.1030 · π

![aniline, ωB97X (2,2), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/wb_22_25A.svg)**a** 25A · 2.0000\
−0.2974 · π

### ωB97X, (4,4)

S1

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_aniline_wb_44.py.txt)

(a, d)

![aniline, ωB97X (4,4), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/wb_44_26A.svg)**d** 26A · 0.0001\
−0.1216 · π

![aniline, ωB97X (4,4), S1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/wb_44_24A.svg)**a** 24A · 1.9999\
−0.3456 · π

(b, c)

![aniline, ωB97X (4,4), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/wb_44_27A.svg)**c** 27A · 0.0000\
−0.1078 · π

![aniline, ωB97X (4,4), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/wb_44_25A.svg)**b** 25A · 2.0000\
−0.3006 · π

### ωB97X, (6,6)

**S1**

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_aniline_wb_66.py.txt)

(a, f)

![aniline, ωB97X (6,6), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/wb_66_28A.svg)**f** 28A · 0.0000\
−0.0505 · π<sup>f</sup>

![aniline, ωB97X (6,6), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/wb_66_23A.svg)**a** 23A · 2.0000\
−0.4440 · π

(b, e)

![aniline, ωB97X (6,6), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/wb_66_27A.svg)**e** 27A · 0.0001\
−0.1301 · π

![aniline, ωB97X (6,6), S1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/wb_66_24A.svg)**b** 24A · 1.9999\
−0.3623 · π

(c, d)

![aniline, ωB97X (6,6), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/wb_66_26A.svg)**d** 26A · 0.0000\
−0.1473 · π

![aniline, ωB97X (6,6), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/wb_66_25A.svg)**c** 25A · 2.0000\
−0.3177 · π

### ωB97X, (8,8)

S1

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_aniline_wb_88.py.txt)

(a, h)

![aniline, ωB97X (8,8), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/wb_88_28A.svg)**h** 28A · 0.0000\
−0.1077 · σ<sup>f</sup>

![aniline, ωB97X (8,8), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/wb_88_18A.svg)**a** 18A · 2.0000\
−0.5722 · σ

(b, g)

![aniline, ωB97X (8,8), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/wb_88_29A.svg)**g** 29A · 0.0000\
−0.0355 · π<sup>f</sup>

![aniline, ωB97X (8,8), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/wb_88_23A.svg)**b** 23A · 2.0000\
−0.4562 · π

(c, f)

![aniline, ωB97X (8,8), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/wb_88_27A.svg)**f** 27A · 0.0001\
−0.1466 · π

![aniline, ωB97X (8,8), S1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/wb_88_24A.svg)**c** 24A · 1.9999\
−0.3752 · π

(d, e)

![aniline, ωB97X (8,8), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/wb_88_26A.svg)**e** 26A · 0.0000\
−0.2036 · π

![aniline, ωB97X (8,8), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest6_aniline/wb_88_25A.svg)**d** 25A · 2.0000\
−0.3283 · π

[← aminobenzonitrile](https://reksstudio.github.io/main/results/quest/quest6-aminobenzonitrile/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest6-aniline) · [azulene (QUEST6) →](https://reksstudio.github.io/main/results/quest/quest6-azulene/index.md)

## Linked files

[inputs/quest/quest6_aniline_bh_22.py](https://reksstudio.github.io/inputs/quest/quest6_aniline_bh_22.py.txt)

[inputs/quest/quest6_aniline_bh_44.py](https://reksstudio.github.io/inputs/quest/quest6_aniline_bh_44.py.txt)

[inputs/quest/quest6_aniline_bh_66.py](https://reksstudio.github.io/inputs/quest/quest6_aniline_bh_66.py.txt)

[inputs/quest/quest6_aniline_bh_88.py](https://reksstudio.github.io/inputs/quest/quest6_aniline_bh_88.py.txt)

[inputs/quest/quest6_aniline_m08_22.py](https://reksstudio.github.io/inputs/quest/quest6_aniline_m08_22.py.txt)

[inputs/quest/quest6_aniline_m08_44.py](https://reksstudio.github.io/inputs/quest/quest6_aniline_m08_44.py.txt)

[inputs/quest/quest6_aniline_m08_66.py](https://reksstudio.github.io/inputs/quest/quest6_aniline_m08_66.py.txt)

[inputs/quest/quest6_aniline_m08_88.py](https://reksstudio.github.io/inputs/quest/quest6_aniline_m08_88.py.txt)

[inputs/quest/quest6_aniline_wb_22.py](https://reksstudio.github.io/inputs/quest/quest6_aniline_wb_22.py.txt)

[inputs/quest/quest6_aniline_wb_44.py](https://reksstudio.github.io/inputs/quest/quest6_aniline_wb_44.py.txt)

[inputs/quest/quest6_aniline_wb_66.py](https://reksstudio.github.io/inputs/quest/quest6_aniline_wb_66.py.txt)

[inputs/quest/quest6_aniline_wb_88.py](https://reksstudio.github.io/inputs/quest/quest6_aniline_wb_88.py.txt)
