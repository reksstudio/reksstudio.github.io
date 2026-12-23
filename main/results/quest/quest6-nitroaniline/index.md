# nitroaniline — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest6-nitroaniline/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# nitroaniline

QUEST6: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1: order in the TBE list of QUEST6, which holds intramolecular charge-transfer states only; S1 is in general not the lowest singlet.

[S1](#s1) · [Orbitals](#orbitals)

![nitroaniline: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_nitroaniline.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N
* O

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state. q: charge moved between donor and acceptor.

### S1 {#s1}

TBE: A<sub>1</sub> 4.40 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character | q / e |
| - | - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 4.343 | −0.057 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.24 |
| | [**(4,4)**](#bh-44) | **4.395** | **−0.005** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.21 |
| | [(6,6)](#bh-66) | 4.339 | −0.061 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.30 |
| | [(8,8)](#bh-88) | 4.218 | −0.182 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.29 |
| M08-SO | [**(2,2)**](#m08-22) | **4.397** | **−0.003** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.19 |
| | [(4,4)](#m08-44) | 4.369 | −0.031 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.19 |
| | [(6,6)](#m08-66) | 4.293 | −0.107 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.22 |
| | [(8,8)](#m08-88) | 4.191 | −0.209 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.23 |
| ωB97X | [(2,2)](#wb-22) | 4.661 | +0.261 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.21 |
| | [(4,4)](#wb-44) | 4.602 | +0.202 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.20 |
| | [(6,6)](#wb-66) | 4.548 | +0.148 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.26 |
| | [**(8,8)**](#wb-88) | **4.401** | **+0.001** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.24 |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N and O coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitroaniline_bh_22.py.txt)

(a, b)

![nitroaniline, BH\&HLYP (2,2), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/bh_22_37A.svg)**b** 37A · 0.0000\
−0.1290 · π

![nitroaniline, BH\&HLYP (2,2), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/bh_22_36A.svg)**a** 36A · 2.0000\
−0.2918 · π

### BH\&HLYP, (4,4)

**S1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitroaniline_bh_44.py.txt)

(a, d)

![nitroaniline, BH\&HLYP (4,4), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/bh_44_38A.svg)**d** 38A · 0.0001\
−0.1230 · π

![nitroaniline, BH\&HLYP (4,4), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/bh_44_35A.svg)**a** 35A · 1.9999\
−0.3366 · π

(b, c)

![nitroaniline, BH\&HLYP (4,4), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/bh_44_37A.svg)**c** 37A · 0.0000\
−0.1343 · π

![nitroaniline, BH\&HLYP (4,4), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/bh_44_36A.svg)**b** 36A · 2.0000\
−0.2924 · π

### BH\&HLYP, (6,6)

S1

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitroaniline_bh_66.py.txt)

(a, f)

![nitroaniline, BH\&HLYP (6,6), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/bh_66_37A.svg)**f** 37A · 0.0000\
−0.1430 · π

![nitroaniline, BH\&HLYP (6,6), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/bh_66_34A.svg)**a** 34A · 2.0000\
−0.3572 · π

(b, e)

![nitroaniline, BH\&HLYP (6,6), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/bh_66_38A.svg)**e** 38A · 0.0000\
−0.0898 · π

![nitroaniline, BH\&HLYP (6,6), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/bh_66_35A.svg)**b** 35A · 2.0000\
−0.3354 · π

(c, d)

![nitroaniline, BH\&HLYP (6,6), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/bh_66_39A.svg)**d** 39A · 0.0000\
−0.0757 · π

![nitroaniline, BH\&HLYP (6,6), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/bh_66_36A.svg)**c** 36A · 2.0000\
−0.2843 · π

### BH\&HLYP, (8,8)

S1

SA: PPS1, OSS1 (a→h), OSS26 (b→h), OSS2 (b→g), OSS59 (c→h), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitroaniline_bh_88.py.txt)

(a, h)

![nitroaniline, BH\&HLYP (8,8), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/bh_88_37A.svg)**h** 37A · 0.0000\
−0.1471 · π

![nitroaniline, BH\&HLYP (8,8), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/bh_88_31A.svg)**a** 31A · 2.0000\
−0.4202 · π

(b, g)

![nitroaniline, BH\&HLYP (8,8), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/bh_88_39A.svg)**g** 39A · 0.0000\
−0.0857 · π

![nitroaniline, BH\&HLYP (8,8), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/bh_88_34A.svg)**b** 34A · 2.0000\
−0.3613 · π

(c, f)

![nitroaniline, BH\&HLYP (8,8), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/bh_88_38A.svg)**f** 38A · 0.0000\
−0.1100 · π

![nitroaniline, BH\&HLYP (8,8), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/bh_88_35A.svg)**c** 35A · 2.0000\
−0.3466 · π

(d, e)

![nitroaniline, BH\&HLYP (8,8), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/bh_88_40A.svg)**e** 40A · 0.0000\
−0.0550 · π

![nitroaniline, BH\&HLYP (8,8), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/bh_88_36A.svg)**d** 36A · 2.0000\
−0.2898 · π

### M08-SO, (2,2)

**S1**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitroaniline_m08_22.py.txt)

(a, b)

![nitroaniline, M08-SO (2,2), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/m08_22_37A.svg)**b** 37A · 0.0000\
−0.1428 · π

![nitroaniline, M08-SO (2,2), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/m08_22_36A.svg)**a** 36A · 2.0000\
−0.3034 · π

### M08-SO, (4,4)

S1

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitroaniline_m08_44.py.txt)

(a, d)

![nitroaniline, M08-SO (4,4), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/m08_44_38A.svg)**d** 38A · 0.0000\
−0.1196 · π

![nitroaniline, M08-SO (4,4), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/m08_44_35A.svg)**a** 35A · 2.0000\
−0.3456 · π

(b, c)

![nitroaniline, M08-SO (4,4), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/m08_44_37A.svg)**c** 37A · 0.0000\
−0.1401 · π

![nitroaniline, M08-SO (4,4), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/m08_44_36A.svg)**b** 36A · 2.0000\
−0.3038 · π

### M08-SO, (6,6)

S1

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitroaniline_m08_66.py.txt)

(a, f)

![nitroaniline, M08-SO (6,6), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/m08_66_37A.svg)**f** 37A · 0.0000\
−0.1573 · π

![nitroaniline, M08-SO (6,6), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/m08_66_34A.svg)**a** 34A · 2.0000\
−0.3695 · π

(b, e)

![nitroaniline, M08-SO (6,6), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/m08_66_38A.svg)**e** 38A · 0.0000\
−0.1070 · π

![nitroaniline, M08-SO (6,6), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/m08_66_35A.svg)**b** 35A · 2.0000\
−0.3491 · π

(c, d)

![nitroaniline, M08-SO (6,6), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/m08_66_39A.svg)**d** 39A · 0.0000\
−0.0910 · π

![nitroaniline, M08-SO (6,6), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/m08_66_36A.svg)**c** 36A · 2.0000\
−0.2977 · π

### M08-SO, (8,8)

S1

SA: PPS1, OSS1 (a→h), OSS26 (b→h), OSS2 (b→g), OSS59 (c→h), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitroaniline_m08_88.py.txt)

(a, h)

![nitroaniline, M08-SO (8,8), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/m08_88_37A.svg)**h** 37A · 0.0000\
−0.1629 · π

![nitroaniline, M08-SO (8,8), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/m08_88_31A.svg)**a** 31A · 2.0000\
−0.4323 · π

(b, g)

![nitroaniline, M08-SO (8,8), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/m08_88_39A.svg)**g** 39A · 0.0000\
−0.0905 · π

![nitroaniline, M08-SO (8,8), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/m08_88_34A.svg)**b** 34A · 2.0000\
−0.3741 · π

(c, f)

![nitroaniline, M08-SO (8,8), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/m08_88_38A.svg)**f** 38A · 0.0000\
−0.1285 · π

![nitroaniline, M08-SO (8,8), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/m08_88_35A.svg)**c** 35A · 2.0000\
−0.3583 · π

(d, e)

![nitroaniline, M08-SO (8,8), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/m08_88_40A.svg)**e** 40A · 0.0000\
−0.0728 · π<sup>f</sup>

![nitroaniline, M08-SO (8,8), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/m08_88_36A.svg)**d** 36A · 2.0000\
−0.3013 · π

### ωB97X, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitroaniline_wb_22.py.txt)

(a, b)

![nitroaniline, ωB97X (2,2), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/wb_22_37A.svg)**b** 37A · 0.0000\
−0.1656 · π

![nitroaniline, ωB97X (2,2), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/wb_22_36A.svg)**a** 36A · 2.0000\
−0.3352 · π

### ωB97X, (4,4)

S1

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitroaniline_wb_44.py.txt)

(a, d)

![nitroaniline, ωB97X (4,4), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/wb_44_38A.svg)**d** 38A · 0.0001\
−0.1470 · π

![nitroaniline, ωB97X (4,4), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/wb_44_34A.svg)**a** 34A · 1.9999\
−0.3798 · π

(b, c)

![nitroaniline, ωB97X (4,4), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/wb_44_37A.svg)**c** 37A · 0.0000\
−0.1616 · π

![nitroaniline, ωB97X (4,4), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/wb_44_36A.svg)**b** 36A · 2.0000\
−0.3353 · π

### ωB97X, (6,6)

S1

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitroaniline_wb_66.py.txt)

(a, f)

![nitroaniline, ωB97X (6,6), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/wb_66_37A.svg)**f** 37A · 0.0000\
−0.1829 · π

![nitroaniline, ωB97X (6,6), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/wb_66_33A.svg)**a** 33A · 2.0000\
−0.3975 · π

(b, e)

![nitroaniline, ωB97X (6,6), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/wb_66_38A.svg)**e** 38A · 0.0000\
−0.1325 · π

![nitroaniline, ωB97X (6,6), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/wb_66_35A.svg)**b** 35A · 2.0000\
−0.3804 · π

(c, d)

![nitroaniline, ωB97X (6,6), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/wb_66_39A.svg)**d** 39A · 0.0000\
−0.1073 · π

![nitroaniline, ωB97X (6,6), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/wb_66_36A.svg)**c** 36A · 2.0000\
−0.3293 · π

### ωB97X, (8,8)

**S1**

SA: PPS1, OSS1 (a→h), OSS26 (b→h), OSS2 (b→g), OSS59 (c→h), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitroaniline_wb_88.py.txt)

(a, h)

![nitroaniline, ωB97X (8,8), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/wb_88_37A.svg)**h** 37A · 0.0000\
−0.1886 · π

![nitroaniline, ωB97X (8,8), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/wb_88_31A.svg)**a** 31A · 2.0000\
−0.4668 · π

(b, g)

![nitroaniline, ωB97X (8,8), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/wb_88_39A.svg)**g** 39A · 0.0000\
−0.1210 · π

![nitroaniline, ωB97X (8,8), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/wb_88_34A.svg)**b** 34A · 2.0000\
−0.4039 · π

(c, f)

![nitroaniline, ωB97X (8,8), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/wb_88_38A.svg)**f** 38A · 0.0000\
−0.1555 · π

![nitroaniline, ωB97X (8,8), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/wb_88_35A.svg)**c** 35A · 2.0000\
−0.3893 · π

(d, e)

![nitroaniline, ωB97X (8,8), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/wb_88_40A.svg)**e** 40A · 0.0000\
−0.0677 · π

![nitroaniline, ωB97X (8,8), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_nitroaniline/wb_88_36A.svg)**d** 36A · 2.0000\
−0.3319 · π

[← N-phenylpyrrole](https://reksstudio.github.io/main/results/quest/quest6-n-phenylpyrrole/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest6-nitroaniline) · [nitrobenzene →](https://reksstudio.github.io/main/results/quest/quest6-nitrobenzene/index.md)

## Linked files

[inputs/quest/quest6_nitroaniline_bh_22.py](https://reksstudio.github.io/inputs/quest/quest6_nitroaniline_bh_22.py.txt)

[inputs/quest/quest6_nitroaniline_bh_44.py](https://reksstudio.github.io/inputs/quest/quest6_nitroaniline_bh_44.py.txt)

[inputs/quest/quest6_nitroaniline_bh_66.py](https://reksstudio.github.io/inputs/quest/quest6_nitroaniline_bh_66.py.txt)

[inputs/quest/quest6_nitroaniline_bh_88.py](https://reksstudio.github.io/inputs/quest/quest6_nitroaniline_bh_88.py.txt)

[inputs/quest/quest6_nitroaniline_m08_22.py](https://reksstudio.github.io/inputs/quest/quest6_nitroaniline_m08_22.py.txt)

[inputs/quest/quest6_nitroaniline_m08_44.py](https://reksstudio.github.io/inputs/quest/quest6_nitroaniline_m08_44.py.txt)

[inputs/quest/quest6_nitroaniline_m08_66.py](https://reksstudio.github.io/inputs/quest/quest6_nitroaniline_m08_66.py.txt)

[inputs/quest/quest6_nitroaniline_m08_88.py](https://reksstudio.github.io/inputs/quest/quest6_nitroaniline_m08_88.py.txt)

[inputs/quest/quest6_nitroaniline_wb_22.py](https://reksstudio.github.io/inputs/quest/quest6_nitroaniline_wb_22.py.txt)

[inputs/quest/quest6_nitroaniline_wb_44.py](https://reksstudio.github.io/inputs/quest/quest6_nitroaniline_wb_44.py.txt)

[inputs/quest/quest6_nitroaniline_wb_66.py](https://reksstudio.github.io/inputs/quest/quest6_nitroaniline_wb_66.py.txt)

[inputs/quest/quest6_nitroaniline_wb_88.py](https://reksstudio.github.io/inputs/quest/quest6_nitroaniline_wb_88.py.txt)
