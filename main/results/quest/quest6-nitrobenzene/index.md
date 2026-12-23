# nitrobenzene — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest6-nitrobenzene/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# nitrobenzene

QUEST6: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1: order in the TBE list of QUEST6, which holds intramolecular charge-transfer states only; S1 is in general not the lowest singlet.

[S1](#s1) · [Orbitals](#orbitals)

![nitrobenzene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_nitrobenzene.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N
* O

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state. q: charge moved between donor and acceptor.

### S1 {#s1}

TBE: A<sub>1</sub> 5.41 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character | q / e |
| - | - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 5.213 | −0.197 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.26 |
| | [**(4,4)**](#bh-44) | **5.345** | **−0.065** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.21 |
| | [(6,6)](#bh-66) | 5.261 | −0.149 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.26 |
| | [(8,8)](#bh-88) | 5.008 | −0.402 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.28 |
| M08-SO | [(2,2)](#m08-22) | 5.233 | −0.177 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.22 |
| | [**(4,4)**](#m08-44) | **5.252** | **−0.158** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.17 |
| | [(6,6)](#m08-66) | 6.270 | +0.860 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.18 |
| | [(8,8)](#m08-88) | 6.273 | +0.863 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.18 |
| ωB97X | [(2,2)](#wb-22) | 5.484 | +0.074 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.23 |
| | [**(4,4)**](#wb-44) | **5.457** | **+0.047** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.20 |
| | [(6,6)](#wb-66) | 6.622 | +1.212 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.19 |
| | [(8,8)](#wb-88) | 5.159 | −0.251 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.22 |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>; N and O coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitrobenzene_bh_22.py.txt)

(a, b)

![nitrobenzene, BH\&HLYP (2,2), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/bh_22_33A.svg)**b** 33A · 0.0000\
−0.1602 · π

![nitrobenzene, BH\&HLYP (2,2), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/bh_22_31A.svg)**a** 31A · 2.0000\
−0.3485 · π

### BH\&HLYP, (4,4)

**S1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitrobenzene_bh_44.py.txt)

(a, d)

![nitrobenzene, BH\&HLYP (4,4), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/bh_44_33A.svg)**d** 33A · 0.0000\
−0.1670 · π

![nitrobenzene, BH\&HLYP (4,4), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/bh_44_31A.svg)**a** 31A · 2.0000\
−0.3494 · π

(b, c)

![nitrobenzene, BH\&HLYP (4,4), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/bh_44_34A.svg)**c** 34A · 0.0002\
−0.1322 · π

![nitrobenzene, BH\&HLYP (4,4), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/bh_44_32A.svg)**b** 32A · 1.9998\
−0.3438 · π

### BH\&HLYP, (6,6)

S1

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitrobenzene_bh_66.py.txt)

(a, f)

![nitrobenzene, BH\&HLYP (6,6), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/bh_66_33A.svg)**f** 33A · 0.0001\
−0.1693 · π

![nitrobenzene, BH\&HLYP (6,6), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/bh_66_30A.svg)**a** 30A · 1.9999\
−0.3680 · π

(b, e)

![nitrobenzene, BH\&HLYP (6,6), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/bh_66_35A.svg)**e** 35A · 0.0000\
−0.0844 · π

![nitrobenzene, BH\&HLYP (6,6), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/bh_66_32A.svg)**b** 32A · 2.0000\
−0.3408 · π

(c, d)

![nitrobenzene, BH\&HLYP (6,6), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/bh_66_34A.svg)**d** 34A · 0.0000\
−0.1063 · π

![nitrobenzene, BH\&HLYP (6,6), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/bh_66_31A.svg)**c** 31A · 2.0000\
−0.3427 · π

### BH\&HLYP, (8,8)

S1

SA: PPS1, OSS1 (a→h), OSS25 (a→g), OSS2 (b→g), OSS11 (c→g), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitrobenzene_bh_88.py.txt)

(a, h)

![nitrobenzene, BH\&HLYP (8,8), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/bh_88_39A.svg)**h** 39A · 0.0000\
0.0216 · π

![nitrobenzene, BH\&HLYP (8,8), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/bh_88_26A.svg)**a** 26A · 2.0000\
−0.4752 · π

(b, g)

![nitrobenzene, BH\&HLYP (8,8), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/bh_88_33A.svg)**g** 33A · 0.0000\
−0.1700 · π

![nitrobenzene, BH\&HLYP (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/bh_88_30A.svg)**b** 30A · 2.0000\
−0.3711 · π

(c, f)

![nitrobenzene, BH\&HLYP (8,8), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/bh_88_35A.svg)**f** 35A · 0.0000\
−0.0992 · π

![nitrobenzene, BH\&HLYP (8,8), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/bh_88_31A.svg)**c** 31A · 2.0000\
−0.3489 · π

(d, e)

![nitrobenzene, BH\&HLYP (8,8), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/bh_88_34A.svg)**e** 34A · 0.0001\
−0.1439 · π

![nitrobenzene, BH\&HLYP (8,8), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/bh_88_32A.svg)**d** 32A · 1.9999\
−0.3476 · π

### M08-SO, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitrobenzene_m08_22.py.txt)

(a, b)

![nitrobenzene, M08-SO (2,2), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/m08_22_33A.svg)**b** 33A · 0.0000\
−0.1761 · π

![nitrobenzene, M08-SO (2,2), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/m08_22_31A.svg)**a** 31A · 2.0000\
−0.3609 · π

### M08-SO, (4,4)

**S1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitrobenzene_m08_44.py.txt)

(a, d)

![nitrobenzene, M08-SO (4,4), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/m08_44_33A.svg)**d** 33A · 0.0000\
−0.1828 · π

![nitrobenzene, M08-SO (4,4), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/m08_44_31A.svg)**a** 31A · 2.0000\
−0.3631 · π

(b, c)

![nitrobenzene, M08-SO (4,4), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/m08_44_34A.svg)**c** 34A · 0.0000\
−0.1515 · π

![nitrobenzene, M08-SO (4,4), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/m08_44_32A.svg)**b** 32A · 2.0000\
−0.3586 · π

### M08-SO, (6,6)

S1

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitrobenzene_m08_66.py.txt)

(a, f)

![nitrobenzene, M08-SO (6,6), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/m08_66_33A.svg)**f** 33A · 0.0000\
−0.1841 · π

![nitrobenzene, M08-SO (6,6), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/m08_66_30A.svg)**a** 30A · 2.0000\
−0.3798 · π

(b, e)

![nitrobenzene, M08-SO (6,6), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/m08_66_35A.svg)**e** 35A · 0.0000\
−0.1012 · π

![nitrobenzene, M08-SO (6,6), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/m08_66_32A.svg)**b** 32A · 2.0000\
−0.3553 · π

(c, d)

![nitrobenzene, M08-SO (6,6), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/m08_66_34A.svg)**d** 34A · 0.0000\
−0.1244 · π

![nitrobenzene, M08-SO (6,6), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/m08_66_31A.svg)**c** 31A · 2.0000\
−0.3575 · π

### M08-SO, (8,8)

S1

SA: PPS1, OSS1 (a→h), OSS25 (a→g), OSS2 (b→g), OSS11 (c→g), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitrobenzene_m08_88.py.txt)

(a, h)

![nitrobenzene, M08-SO (8,8), S1, orbital 42A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/m08_88_42A.svg)**h** 42A · 0.0000\
0.0046 · π

![nitrobenzene, M08-SO (8,8), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/m08_88_25A.svg)**a** 25A · 2.0000\
−0.4869 · π

(b, g)

![nitrobenzene, M08-SO (8,8), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/m08_88_33A.svg)**g** 33A · 0.0000\
−0.1843 · π

![nitrobenzene, M08-SO (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/m08_88_30A.svg)**b** 30A · 2.0000\
−0.3812 · π

(c, f)

![nitrobenzene, M08-SO (8,8), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/m08_88_35A.svg)**f** 35A · 0.0000\
−0.1133 · π

![nitrobenzene, M08-SO (8,8), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/m08_88_31A.svg)**c** 31A · 2.0000\
−0.3611 · π

(d, e)

![nitrobenzene, M08-SO (8,8), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/m08_88_34A.svg)**e** 34A · 0.0000\
−0.1579 · π

![nitrobenzene, M08-SO (8,8), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/m08_88_32A.svg)**d** 32A · 2.0000\
−0.3607 · π

### ωB97X, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitrobenzene_wb_22.py.txt)

(a, b)

![nitrobenzene, ωB97X (2,2), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/wb_22_33A.svg)**b** 33A · 0.0000\
−0.2000 · π

![nitrobenzene, ωB97X (2,2), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/wb_22_30A.svg)**a** 30A · 2.0000\
−0.3954 · π

### ωB97X, (4,4)

**S1**

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitrobenzene_wb_44.py.txt)

(a, d)

![nitrobenzene, ωB97X (4,4), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/wb_44_33A.svg)**d** 33A · 0.0000\
−0.1933 · π

![nitrobenzene, ωB97X (4,4), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/wb_44_30A.svg)**a** 30A · 2.0000\
−0.3974 · π

(b, c)

![nitrobenzene, ωB97X (4,4), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/wb_44_34A.svg)**c** 34A · 0.0001\
−0.1762 · π

![nitrobenzene, ωB97X (4,4), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/wb_44_31A.svg)**b** 31A · 1.9999\
−0.3942 · π

### ωB97X, (6,6)

S1

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitrobenzene_wb_66.py.txt)

(a, f)

![nitrobenzene, ωB97X (6,6), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/wb_66_33A.svg)**f** 33A · 0.0000\
−0.2112 · π

![nitrobenzene, ωB97X (6,6), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/wb_66_30A.svg)**a** 30A · 2.0000\
−0.4072 · π

(b, e)

![nitrobenzene, ωB97X (6,6), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/wb_66_35A.svg)**e** 35A · 0.0000\
−0.1219 · π

![nitrobenzene, ωB97X (6,6), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/wb_66_31A.svg)**b** 31A · 2.0000\
−0.3898 · π

(c, d)

![nitrobenzene, ωB97X (6,6), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/wb_66_34A.svg)**d** 34A · 0.0000\
−0.1515 · π

![nitrobenzene, ωB97X (6,6), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/wb_66_32A.svg)**c** 32A · 2.0000\
−0.3898 · π

### ωB97X, (8,8)

S1

SA: PPS1, OSS1 (a→h), OSS25 (a→g), OSS2 (b→g), OSS11 (c→g), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitrobenzene_wb_88.py.txt)

(a, h)

![nitrobenzene, ωB97X (8,8), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/wb_88_36A.svg)**h** 36A · 0.0000\
−0.0110 · π

![nitrobenzene, ωB97X (8,8), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/wb_88_25A.svg)**a** 25A · 2.0000\
−0.5242 · π

(b, g)

![nitrobenzene, ωB97X (8,8), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/wb_88_33A.svg)**g** 33A · 0.0000\
−0.2098 · π

![nitrobenzene, ωB97X (8,8), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/wb_88_29A.svg)**b** 29A · 2.0000\
−0.4067 · π

(c, f)

![nitrobenzene, ωB97X (8,8), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/wb_88_35A.svg)**f** 35A · 0.0000\
−0.1325 · π

![nitrobenzene, ωB97X (8,8), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/wb_88_31A.svg)**c** 31A · 2.0000\
−0.3945 · π

(d, e)

![nitrobenzene, ωB97X (8,8), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/wb_88_34A.svg)**e** 34A · 0.0001\
−0.1839 · π

![nitrobenzene, ωB97X (8,8), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrobenzene/wb_88_32A.svg)**d** 32A · 1.9999\
−0.3931 · π

[← nitroaniline](https://reksstudio.github.io/main/results/quest/quest6-nitroaniline/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest6-nitrobenzene) · [nitrodimethylaniline →](https://reksstudio.github.io/main/results/quest/quest6-nitrodimethylaniline/index.md)

## Linked files

[inputs/quest/quest6_nitrobenzene_bh_22.py](https://reksstudio.github.io/inputs/quest/quest6_nitrobenzene_bh_22.py.txt)

[inputs/quest/quest6_nitrobenzene_bh_44.py](https://reksstudio.github.io/inputs/quest/quest6_nitrobenzene_bh_44.py.txt)

[inputs/quest/quest6_nitrobenzene_bh_66.py](https://reksstudio.github.io/inputs/quest/quest6_nitrobenzene_bh_66.py.txt)

[inputs/quest/quest6_nitrobenzene_bh_88.py](https://reksstudio.github.io/inputs/quest/quest6_nitrobenzene_bh_88.py.txt)

[inputs/quest/quest6_nitrobenzene_m08_22.py](https://reksstudio.github.io/inputs/quest/quest6_nitrobenzene_m08_22.py.txt)

[inputs/quest/quest6_nitrobenzene_m08_44.py](https://reksstudio.github.io/inputs/quest/quest6_nitrobenzene_m08_44.py.txt)

[inputs/quest/quest6_nitrobenzene_m08_66.py](https://reksstudio.github.io/inputs/quest/quest6_nitrobenzene_m08_66.py.txt)

[inputs/quest/quest6_nitrobenzene_m08_88.py](https://reksstudio.github.io/inputs/quest/quest6_nitrobenzene_m08_88.py.txt)

[inputs/quest/quest6_nitrobenzene_wb_22.py](https://reksstudio.github.io/inputs/quest/quest6_nitrobenzene_wb_22.py.txt)

[inputs/quest/quest6_nitrobenzene_wb_44.py](https://reksstudio.github.io/inputs/quest/quest6_nitrobenzene_wb_44.py.txt)

[inputs/quest/quest6_nitrobenzene_wb_66.py](https://reksstudio.github.io/inputs/quest/quest6_nitrobenzene_wb_66.py.txt)

[inputs/quest/quest6_nitrobenzene_wb_88.py](https://reksstudio.github.io/inputs/quest/quest6_nitrobenzene_wb_88.py.txt)
